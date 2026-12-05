import uuid
import hmac
from pathlib import Path

from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from cryptography.hazmat.primitives import serialization

from app.models import get_db_connection, get_all_evidence
from security.hashing import calculate_file_hash
from security.encryption import encrypt_file
from security.signatures import sign_data, verify_signature

main = Blueprint("main", __name__)

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_FOLDER = BASE_DIR / "instance" / "evidence_uploads"
ENCRYPTED_FOLDER = BASE_DIR / "instance" / "encrypted_evidence"
KEY_PATH = BASE_DIR / "instance" / "encryption.key"
PRIVATE_KEY_PATH = BASE_DIR / "instance" / "private_key.pem"
PUBLIC_KEY_PATH = BASE_DIR / "instance" / "public_key.pem"


def load_encryption_key():
    return KEY_PATH.read_bytes()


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

        UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
        ENCRYPTED_FOLDER.mkdir(parents=True, exist_ok=True)

        stored_filename = f"{uuid.uuid4().hex}_{original_filename}"
        encrypted_filename = f"{stored_filename}.enc"

        file_path = UPLOAD_FOLDER / stored_filename
        encrypted_path = ENCRYPTED_FOLDER / encrypted_filename

        try:
            uploaded_file.save(file_path)

            file_hash = calculate_file_hash(file_path)

            nonce, encrypted_data = encrypt_file(
                file_path, load_encryption_key()
            )

            with open(encrypted_path, "wb") as encrypted_file:
                encrypted_file.write(nonce + encrypted_data)

            signature = sign_data(
                file_hash.encode("utf-8"),
                load_private_key()
            )

            connection = get_db_connection()
            connection.execute(
                """
                INSERT INTO evidence
                (filename, file_hash, signature,
                 stored_filename, encrypted_filename)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    original_filename,
                    file_hash,
                    signature,
                    stored_filename,
                    encrypted_filename
                )
            )
            connection.commit()
            connection.close()

            flash("Evidence uploaded, encrypted and digitally signed!")

        except Exception as error:
            if file_path.exists():
                file_path.unlink()
            if encrypted_path.exists():
                encrypted_path.unlink()
            flash(f"Upload failed: {error}")

        return redirect(url_for("main.home"))

    records = get_all_evidence()
    return render_template("index.html", records=records)


@main.route("/verify/<int:evidence_id>", methods=["POST"])
def verify_evidence(evidence_id):
    connection = get_db_connection()
    record = connection.execute(
        "SELECT * FROM evidence WHERE id = ?",
        (evidence_id,)
    ).fetchone()
    connection.close()

    if record is None:
        flash("Evidence record not found.")
        return redirect(url_for("main.home"))

    stored_filename = record["stored_filename"]

    if not stored_filename:
        flash("Older record. Please upload the evidence again.")
        return redirect(url_for("main.home"))

    if not record["signature"]:
        flash("No RSA signature found. Please upload the evidence again.")
        return redirect(url_for("main.home"))

    file_path = UPLOAD_FOLDER / stored_filename

    if not file_path.is_file():
        flash("Evidence file is missing.")
        return redirect(url_for("main.home"))

    current_hash = calculate_file_hash(file_path)
    original_hash = record["file_hash"]

    if not hmac.compare_digest(current_hash, original_hash):
        flash(f"Evidence #{evidence_id}: MODIFIED - Hash mismatch detected.")
        return redirect(url_for("main.home"))

    signature_valid = verify_signature(
        current_hash.encode("utf-8"),
        record["signature"],
        load_public_key()
    )

    if signature_valid:
        flash(
            f"Evidence #{evidence_id}: ORIGINAL - "
            "SHA-256 and RSA signature verified!"
        )
    else:
        flash(f"Evidence #{evidence_id}: RSA signature verification failed.")

    return redirect(url_for("main.home"))
