import sqlite3
from pathlib import Path

DATABASE_DIR = Path(__file__).resolve().parent.parent / "instance"
DATABASE_PATH = DATABASE_DIR / "evidence.db"

def get_db_connection():
    DATABASE_DIR.mkdir(exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection

def init_db():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS evidence (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            file_hash TEXT NOT NULL,
            signature BLOB,
            encrypted_filename TEXT,
            stored_filename TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    columns = [
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(evidence)"
        ).fetchall()
    ]

    if "stored_filename" not in columns:
        connection.execute(
            "ALTER TABLE evidence ADD COLUMN stored_filename TEXT"
        )

    connection.commit()
    connection.close()

def get_all_evidence():
    connection = get_db_connection()

    records = connection.execute(
        "SELECT * FROM evidence ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return records
