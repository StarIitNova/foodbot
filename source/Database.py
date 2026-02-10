import sqlite3
from typing import Optional


class Database:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self._ensure_tables()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _ensure_tables(self):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_settings (
            username TEXT PRIMARY KEY,
            foodqr_default TEXT
        )
        """)
        conn.commit()
        conn.close()

    def update_foodqr_default(self, username: str, arg: str):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO user_settings (username, foodqr_default)
            VALUES (?, ?)
            ON CONFLICT(username) DO UPDATE SET foodqr_default=excluded.foodqr_default
            """,
            (username, arg),
        )
        conn.commit()
        conn.close()

    def get_foodqr_default(self, username: str):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT foodqr_default FROM user_settings WHERE username = ?", (username,)
        )
        row = cursor.fetchone()
        conn.close()
        return row[0] if row else None

    def delete_user(self, username: str):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM user_settings WHERE username = ?", (username,))
        conn.commit()
        conn.close()
