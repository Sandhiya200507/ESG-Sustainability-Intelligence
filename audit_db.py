import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).resolve().parent / "esg_audit.db"


def initialize_audit_db():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS audit_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_file TEXT,
            decision TEXT NOT NULL,
            comment TEXT,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_audit_record(report_file, decision, comment):
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        INSERT INTO audit_history
        (report_file, decision, comment, created_at)
        VALUES (?, ?, ?, ?)
    """, (
        report_file,
        decision,
        comment,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_audit_records():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    records = connection.execute("""
        SELECT * FROM audit_history
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return [dict(record) for record in records]