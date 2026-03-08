# dedup.py

import sqlite3


class DedupStore:
    def __init__(self, db_path: str = "processed.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS processed (
                post_id TEXT PRIMARY KEY,
                processed_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()

    def is_processed(self, post_id: str) -> bool:
        row = self.conn.execute(
            "SELECT 1 FROM processed WHERE post_id = ?", (post_id,)
        ).fetchone()
        return row is not None

    def mark_processed(self, post_id: str):
        self.conn.execute(
            "INSERT OR IGNORE INTO processed (post_id) VALUES (?)", (post_id,)
        )
        self.conn.commit()

    def cleanup_old(self, days: int = 30):
        """Remove entries older than N days to keep the DB small."""
        self.conn.execute(
            "DELETE FROM processed WHERE processed_at < datetime('now', ?)",
            (f'-{days} days',)
        )
        self.conn.commit()