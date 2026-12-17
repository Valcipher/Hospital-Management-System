import sqlite3
from pathlib import Path


class Database:
    """Owns the SQL connection. All queries go through here."""

    def __init__(self, path=Path(__file__).with_name("hospital.db")):
        self.conn = sqlite3.connect(path)
        self.conn.execute("PRAGMA foreign_keys = ON")

    def execute(self, sql, params=()):
        with self.conn:  # commits, or rolls back on error
            return self.conn.execute(sql, params)

    def query(self, sql, params=()):
        return self.conn.execute(sql, params).fetchall()

    def close(self):
        self.conn.close()
