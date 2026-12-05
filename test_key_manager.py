
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from cryptography.hazmat.primitives import serialization

from security.encryption import generate_key
from security.signatures import generate_keys
import security.key_manager as key_manager


class TestKeyVault(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.instance_dir = Path(self.temp.name) / "instance"

        self.paths = {
            "INSTANCE_DIR": self.instance_dir,
            "AES_KEY_PATH": self.instance_dir / "encryption.key",
            "PRIVATE_KEY_PATH": self.instance_dir / "private_key.pem",
            "PUBLIC_KEY_PATH": self.instance_dir / "public_key.pem",
            "KEY_VAULT_PATH": self.instance_dir / "key_vault.bin"
        }

        self.patchers = []

        for name, value in self.paths.items():
            patcher = patch.object(key_manager, name, value)
            patcher.start()
            self.patchers.append(patcher)

        password_patcher = patch.object(
            key_manager,
            "get_master_password",
            return_value=b"test-master-password"
        )

        password_patcher.start()
        self.patchers.append(password_patcher)

    def tearDown(self):
        for patcher in self.patchers:
            patcher.stop()

        self.temp.cleanup()

    def create_legacy_keys(self):

        self.instance_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        aes_key = generate_key()
        private_key, public_key = generate_keys()

        private_bytes = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )

        public_bytes = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        self.paths["AES_KEY_PATH"].write_bytes(aes_key)
        self.paths["PRIVATE_KEY_PATH"].write_bytes(private_bytes)
        self.paths["PUBLIC_KEY_PATH"].write_bytes(public_bytes)

        return aes_key, private_key, private_bytes

    def test_migrates_existing_keys(self):

        aes_key, private_key, private_bytes = (
            self.create_legacy_keys()
        )

        result = key_manager.initialize_keys()

        self.assertEqual(result["AES"], "migrated")
        self.assertEqual(result["RSA"], "migrated")

        vault_data = self.paths["KEY_VAULT_PATH"].read_bytes()

        self.assertNotIn(aes_key, vault_data)
        self.assertNotIn(private_bytes, vault_data)

        self.assertEqual(key_manager.load_aes_key(), aes_key)

        loaded_private = key_manager.load_private_key()

        self.assertEqual(
            loaded_private.private_numbers(),
            private_key.private_numbers()
        )

    def test_creates_vault_on_fresh_install(self):

        result = key_manager.initialize_keys()

        self.assertEqual(result["AES"], "created")
        self.assertEqual(result["RSA"], "created")

        self.assertTrue(self.paths["KEY_VAULT_PATH"].exists())
        self.assertTrue(self.paths["PUBLIC_KEY_PATH"].exists())

        self.assertEqual(
            len(key_manager.load_aes_key()),
            32
        )

        # Private keys should exist only inside the vault.
        self.assertFalse(self.paths["AES_KEY_PATH"].exists())
        self.assertFalse(self.paths["PRIVATE_KEY_PATH"].exists())

    def test_reuses_existing_vault(self):

        self.create_legacy_keys()

        key_manager.initialize_keys()

        original_vault = (
            self.paths["KEY_VAULT_PATH"].read_bytes()
        )

        result = key_manager.initialize_keys()

        self.assertEqual(result["AES"], "reused")
        self.assertEqual(result["RSA"], "reused")

        self.assertEqual(
            original_vault,
            self.paths["KEY_VAULT_PATH"].read_bytes()
        )

    def test_rejects_wrong_password(self):

        self.create_legacy_keys()
        key_manager.initialize_keys()

        with patch.object(
            key_manager,
            "get_master_password",
            return_value=b"incorrect-password"
        ):
            with self.assertRaisesRegex(
                ValueError,
                "Unable to unlock key vault"
            ):
                key_manager.read_vault()

    def test_rejects_tampered_vault(self):

        self.create_legacy_keys()
        key_manager.initialize_keys()

        vault_path = self.paths["KEY_VAULT_PATH"]

        vault_data = bytearray(vault_path.read_bytes())
        vault_data[-1] ^= 1

        vault_path.write_bytes(vault_data)

        with self.assertRaisesRegex(
            ValueError,
            "Unable to unlock key vault"
        ):
            key_manager.read_vault()

    def test_rejects_incomplete_legacy_keys(self):

        self.instance_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        self.paths["AES_KEY_PATH"].write_bytes(generate_key())

        with self.assertRaises(RuntimeError):
            key_manager.initialize_keys()


if __name__ == "__main__":
    unittest.main(verbosity=2)
