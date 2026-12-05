
import os
import json
import base64
import uuid
import keyring
from keyring.errors import KeyringError

from pathlib import Path

from dotenv import load_dotenv

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from security.encryption import generate_key
from security.signatures import generate_keys


BASE_DIR = Path(__file__).resolve().parent.parent
INSTANCE_DIR = BASE_DIR / "instance"

# Legacy key paths - used only for migration.
AES_KEY_PATH = INSTANCE_DIR / "encryption.key"
PRIVATE_KEY_PATH = INSTANCE_DIR / "private_key.pem"
PUBLIC_KEY_PATH = INSTANCE_DIR / "public_key.pem"

# New encrypted key vault.
KEY_VAULT_PATH = INSTANCE_DIR / "key_vault.bin"

MAGIC = b"DEISKEY1"
SALT_SIZE = 16
NONCE_SIZE = 12


def restrict_private_file_permissions(path):
    """Restrict private file permissions on Unix-like systems."""
    if os.name != "nt" and path.exists():
        os.chmod(path, 0o600)


def get_master_password():
    """Load master password from OS credential storage."""

    # First: Try Windows Credential Manager or OS keyring.
    try:
        password = keyring.get_password(
            "DEIS",
            "master-password"
        )
    except KeyringError:
        password = None

    if password:
        return password.encode("utf-8")

    # Fallback: Use .env for systems without a usable keyring.
    load_dotenv(BASE_DIR / ".env")

    password = os.getenv("DEIS_MASTER_PASSWORD")

    if not password:
        raise RuntimeError(
            "Master password is unavailable. "
            "Configure OS keyring or DEIS_MASTER_PASSWORD."
        )

    return password.encode("utf-8")


def derive_vault_key(password, salt):
    """Derive an AES-256 vault key using Scrypt."""
    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**14,
        r=8,
        p=1
    )

    return kdf.derive(password)


def write_vault(aes_key, private_key):
    """Encrypt AES and RSA private keys into one vault."""
    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

    if KEY_VAULT_PATH.exists():
        raise FileExistsError("Key vault already exists.")

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    payload = json.dumps({
        "version": 1,
        "aes_key": base64.b64encode(aes_key).decode("ascii"),
        "rsa_private_key": base64.b64encode(private_pem).decode("ascii")
    }).encode("utf-8")

    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)

    vault_key = derive_vault_key(
        get_master_password(),
        salt
    )

    ciphertext = AESGCM(vault_key).encrypt(
        nonce,
        payload,
        MAGIC
    )

    vault_data = MAGIC + salt + nonce + ciphertext

    temp_path = INSTANCE_DIR / f".vault-{uuid.uuid4().hex}.tmp"

    try:
        with temp_path.open("xb") as file:
            file.write(vault_data)

        restrict_private_file_permissions(temp_path)

        if KEY_VAULT_PATH.exists():
            raise FileExistsError("Key vault already exists.")

        temp_path.replace(KEY_VAULT_PATH)

        restrict_private_file_permissions(KEY_VAULT_PATH)

    finally:
        if temp_path.exists():
            temp_path.unlink()


def read_vault():
    """Decrypt and load keys from the encrypted vault."""
    if not KEY_VAULT_PATH.is_file():
        raise FileNotFoundError("Encrypted key vault not found.")

    vault_data = KEY_VAULT_PATH.read_bytes()

    minimum_size = len(MAGIC) + SALT_SIZE + NONCE_SIZE + 16

    if len(vault_data) < minimum_size:
        raise ValueError("Key vault is incomplete or corrupted.")

    if not vault_data.startswith(MAGIC):
        raise ValueError("Invalid key vault format.")

    offset = len(MAGIC)

    salt = vault_data[offset:offset + SALT_SIZE]
    offset += SALT_SIZE

    nonce = vault_data[offset:offset + NONCE_SIZE]
    offset += NONCE_SIZE

    ciphertext = vault_data[offset:]

    vault_key = derive_vault_key(
        get_master_password(),
        salt
    )

    try:
        plaintext = AESGCM(vault_key).decrypt(
            nonce,
            ciphertext,
            MAGIC
        )
    except InvalidTag as error:
        raise ValueError(
            "Unable to unlock key vault. Check password or vault integrity."
        ) from error

    payload = json.loads(plaintext.decode("utf-8"))

    if payload.get("version") != 1:
        raise ValueError("Unsupported key vault version.")

    aes_key = base64.b64decode(
        payload["aes_key"],
        validate=True
    )

    private_pem = base64.b64decode(
        payload["rsa_private_key"],
        validate=True
    )

    if len(aes_key) != 32:
        raise ValueError("Invalid AES key inside vault.")

    private_key = serialization.load_pem_private_key(
        private_pem,
        password=None
    )

    return aes_key, private_key


def validate_public_key(private_key):
    """Check that the stored public key matches the private key."""
    expected_public = private_key.public_key()

    if PUBLIC_KEY_PATH.exists():
        stored_public = serialization.load_pem_public_key(
            PUBLIC_KEY_PATH.read_bytes()
        )

        if (
            stored_public.public_numbers()
            != expected_public.public_numbers()
        ):
            raise ValueError("RSA public and private keys do not match.")

    return expected_public


def save_public_key(public_key):
    """Save the non-secret RSA public key if it is missing."""
    if not PUBLIC_KEY_PATH.exists():
        public_bytes = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        PUBLIC_KEY_PATH.write_bytes(public_bytes)


def initialize_keys():
    """Initialize or migrate keys into password-protected storage."""
    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

    # Existing encrypted vault.
    if KEY_VAULT_PATH.exists():
        _, private_key = read_vault()

        public_key = validate_public_key(private_key)
        save_public_key(public_key)

        restrict_private_file_permissions(KEY_VAULT_PATH)

        return {
            "AES": "reused",
            "RSA": "reused"
        }

    # Migrate existing plaintext keys without changing them.
    legacy_exists = (
        AES_KEY_PATH.exists()
        or PRIVATE_KEY_PATH.exists()
        or PUBLIC_KEY_PATH.exists()
    )

    if legacy_exists:

        if not AES_KEY_PATH.is_file() or not PRIVATE_KEY_PATH.is_file():
            raise RuntimeError(
                "Legacy key files are incomplete. Restore the backup first."
            )

        aes_key = AES_KEY_PATH.read_bytes()

        if len(aes_key) != 32:
            raise ValueError("Existing AES key is invalid.")

        private_key = serialization.load_pem_private_key(
            PRIVATE_KEY_PATH.read_bytes(),
            password=None
        )

        public_key = validate_public_key(private_key)

        write_vault(aes_key, private_key)

        save_public_key(public_key)

        return {
            "AES": "migrated",
            "RSA": "migrated"
        }

    # Fresh installation: generate keys.
    aes_key = generate_key()
    private_key, public_key = generate_keys()

    write_vault(aes_key, private_key)
    save_public_key(public_key)

    return {
        "AES": "created",
        "RSA": "created"
    }


def load_aes_key():
    """Load AES key from the encrypted vault."""
    aes_key, _ = read_vault()
    return aes_key


def load_private_key():
    """Load RSA private key from the encrypted vault."""
    _, private_key = read_vault()
    return private_key


def load_public_key():
    """Load and validate the RSA public key."""
    _, private_key = read_vault()
    return validate_public_key(private_key)
