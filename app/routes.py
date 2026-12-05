
import uuid
import hmac
from pathlib import Path

from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, current_app
)
from werkzeug.utils import secure_filename
from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidTag

from app.models import get_db_connection, get_all_evidence
from security.hashing import calculate_data_hash
from security.encryption import (
    encrypt_data, decrypt_data, NONCE_SIZE
)
from security.signatures import sign_data, verify_signature

main = Blueprint("main", __name__)

BASE_DIR = Path(__file__).resolve().parent.parent
ENCRYPTED_FOLDER = BASE_DIR / "instance" / "encrypted_evidence"

KEY_PATH = BASE_DIR / "instance" / "encryption.key"
PRIVATE_KEY_PATH = BASE_DIR / "instance" / "private_key.pem"
PUBLIC_KEY_PATH = BASE_DIR / "instance" / "public_key.pem"


def load_encryption_key():
    key = KEY_PATH.read_bytes()

    if len(key) != 32:
        raise ValueError("Invalid AES-256 key.")

    return key


def load_private_key():
    return serialization.load_pem_private_key(
        PRIVATE_KEY_PATH.read_bytes(),
        password=None
    )


def load_public_key():
    return serialization.load_pem_public_key(
        PUBLIC_KEY_PATH.read_bytes()
    )


@main.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        uploaded_file = request.files.get("evidence")

        if not uploaded_file or not uploaded_file.filename:
            flash("Please select a file.")
            return redirect(url_for("main.home"))

        original_filename = secure_filename(uploaded_file.filename)

        if not original_filename:
            flash("Invalid filename.")
            return redirect(url_for("main.home"))

        encrypted_path = None
        database_saved = False

        try:
            # Read uploaded evidence into memory.
            evidence_data = uploaded_file.read()

            if not evidence_data:
                flash("The selected file is empty.")
                return redirect(url_for("main.home"))

            # Step 1: Calculate original evidence hash.
            file_hash = calculate_data_hash(evidence_data)

            # Step 2: Encrypt evidence using AES-256-GCM.
            nonce, encrypted_data = encrypt_data(
                evidence_data,
                load_encryption_key()
            )

            # Step 3: Save nonce + ciphertext only.
            ENCRYPTED_FOLDER.mkdir(
                parents=True,
                exist_ok=True
            )

            encrypted_filename = (
                f"{uuid.uuid4().hex}_{original_filename}.enc"
            )

            encrypted_path = ENCRYPTED_FOLDER / encrypted_filename

            encrypted_path.write_bytes(nonce + encrypted_data)

            # Step 4: Digitally sign the original evidence hash.
            signature = sign_data(
                file_hash.encode("utf-8"),
                load_private_key()
            )

            # Step 5: Save evidence metadata in SQLite.
            connection = get_db_connection()

            try:
                connection.execute(
                    """
                    INSERT INTO evidence
                    (filename, file_hash, signature, encrypted_filename)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        original_filename,
                        file_hash,
                        signature,
                        encrypted_filename
                    )
                )

                connection.commit()
                database_saved = True

            finally:
                connection.close()

            flash("Evidence uploaded, encrypted and digitally signed!")

        except Exception:
            if encrypted_path and encrypted_path.exists() and not database_saved:
                encrypted_path.unlink()

            current_app.logger.exception("Evidence upload failed.")
            flash("Upload failed. Check the application logs.")

        return redirect(url_for("main.home"))

    records = get_all_evidence()

    return render_template("index.html", records=records)


@main.route("/verify/<int:evidence_id>", methods=["POST"])
def verify_evidence(evidence_id):

    connection = get_db_connection()

    try:
        record = connection.execute(
            "SELECT * FROM evidence WHERE id = ?",
            (evidence_id,)
        ).fetchone()

    finally:
        connection.close()

    if record is None:
        flash("Evidence record not found.")
        return redirect(url_for("main.home"))

    encrypted_filename = record["encrypted_filename"]

    if not encrypted_filename:
        flash("No encrypted evidence found. Please re-upload this file.")
        return redirect(url_for("main.home"))

    if not record["signature"]:
        flash("No digital signature found.")
        return redirect(url_for("main.home"))

    safe_filename = secure_filename(encrypted_filename)

    if not safe_filename:
        flash("Invalid encrypted filename.")
        return redirect(url_for("main.home"))

    encrypted_path = ENCRYPTED_FOLDER / safe_filename

    if not encrypted_path.is_file():
        flash("Encrypted evidence file is missing.")
        return redirect(url_for("main.home"))

    try:
        # Step 1: Read encrypted file.
        encrypted_blob = encrypted_path.read_bytes()

        # 12-byte nonce + 16-byte minimum GCM authentication tag.
        if len(encrypted_blob) < NONCE_SIZE + 16:
            flash("Encrypted evidence is incomplete or corrupted.")
            return redirect(url_for("main.home"))

        # Step 2: Separate nonce and ciphertext.
        nonce = encrypted_blob[:NONCE_SIZE]
        ciphertext = encrypted_blob[NONCE_SIZE:]

        # Step 3: Decrypt evidence in memory.
        original_data = decrypt_data(
            nonce,
            ciphertext,
            load_encryption_key()
        )

        # Step 4: Recalculate SHA-256 hash.
        current_hash = calculate_data_hash(original_data)

        original_hash = record["file_hash"]

        if not hmac.compare_digest(current_hash, original_hash):
            flash("Evidence modified: SHA-256 hash mismatch.")
            return redirect(url_for("main.home"))

        # Step 5: Verify RSA digital signature.
        signature_valid = verify_signature(
            current_hash.encode("utf-8"),
            record["signature"],
            load_public_key()
        )

        if signature_valid:
            flash(
                f"Evidence #{evidence_id}: ORIGINAL - "
                "AES decryption, SHA-256 and RSA signature verified!"
            )
        else:
            flash("RSA digital signature verification failed.")

    except InvalidTag:
        flash("Evidence authentication failed. Encrypted data may be modified.")

    except Exception:
        current_app.logger.exception("Evidence verification failed.")
        flash("Verification failed. Check application logs.")

    return redirect(url_for("main.home"))
