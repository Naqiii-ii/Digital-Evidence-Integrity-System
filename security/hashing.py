import hashlib


def calculate_data_hash(data: bytes) -> str:
    """Calculate SHA-256 hash directly from bytes."""
    return hashlib.sha256(data).hexdigest()


def calculate_file_hash(file_path):
    """Calculate SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()