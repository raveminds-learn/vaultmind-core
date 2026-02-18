"""
SQLite Client

Stores structured financial data: transactions, categories, user profile.
All data lives in /app/data/sqlite/vaultmind.db on the host machine.
"""

import os
import sqlite3
from datetime import datetime

SQLITE_PATH = os.getenv("SQLITE_PATH", "/app/data/sqlite/vaultmind.db")

class SQLiteClient:

    def __init__(self):
        self.path = SQLITE_PATH
        self._init_schema()

    def _connect(self):
        return sqlite3.connect(self.path)

    def _init_schema(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id          TEXT PRIMARY KEY,
                    date        TEXT NOT NULL,
                    description TEXT NOT NULL,
                    amount      REAL NOT NULL,
                    category    TEXT,
                    source_file TEXT,
                    created_at  TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def insert_transactions(self, rows: list[dict]):
        with self._connect() as conn:
            conn.executemany("""
                INSERT OR IGNORE INTO transactions
                (id, date, description, amount, category, source_file)
                VALUES (:id, :date, :description, :amount, :category, :source_file)
            """, rows)

    def get_transactions(self, month: str = None, category: str = None) -> dict:
        query  = "SELECT * FROM transactions WHERE 1=1"
        params = []
        if month:
            query += " AND date LIKE ?"
            params.append(f"{month}%")
        if category:
            query += " AND category = ?"
            params.append(category)
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(query, params).fetchall()
        return {"transactions": [dict(r) for r in rows]}

    def get_spend_by_category(self, month: str = None) -> dict:
        query  = "SELECT category, SUM(amount) as total FROM transactions WHERE amount < 0"
        params = []
        if month:
            query += " AND date LIKE ?"
            params.append(f"{month}%")
        query += " GROUP BY category ORDER BY total ASC"
        with self._connect() as conn:
            rows = conn.execute(query, params).fetchall()
        return {"categories": [{"category": r[0], "total": abs(r[1])} for r in rows]}

    def get_anomalies(self, threshold_multiplier: float = 2.0) -> list:
        query = """
            SELECT t.*, avg_cat.avg_amount
            FROM transactions t
            JOIN (
                SELECT category, AVG(ABS(amount)) as avg_amount
                FROM transactions WHERE amount < 0
                GROUP BY category
            ) avg_cat ON t.category = avg_cat.category
            WHERE ABS(t.amount) > avg_cat.avg_amount * ?
            AND t.amount < 0
        """
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(query, [threshold_multiplier]).fetchall()
        return [dict(r) for r in rows]

    def compare_months(self, month_a: str, month_b: str) -> dict:
        def get_totals(month):
            with self._connect() as conn:
                rows = conn.execute("""
                    SELECT category, SUM(amount) as total
                    FROM transactions WHERE date LIKE ? AND amount < 0
                    GROUP BY category
                """, [f"{month}%"]).fetchall()
            return {r[0]: abs(r[1]) for r in rows}
        a = get_totals(month_a)
        b = get_totals(month_b)
        all_cats = set(list(a.keys()) + list(b.keys()))
        return {
            "month_a": month_a,
            "month_b": month_b,
            "comparison": [
                {
                    "category": cat,
                    "month_a_total": a.get(cat, 0),
                    "month_b_total": b.get(cat, 0),
                    "delta": b.get(cat, 0) - a.get(cat, 0)
                }
                for cat in sorted(all_cats)
            ]
        }
