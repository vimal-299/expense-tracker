import sqlite3
from contextlib import closing

DB_PATH = "data/expenses.db"

def init_db():
    """Create the expenses table if not exists."""
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                store_name TEXT,
                date TEXT,
                item_name TEXT,
                quantity REAL,
                price REAL,
                total REAL,
                payment_method TEXT
            )
        """)
        conn.commit()

def insert_expense(store_name, date, items, total, payment_method):
    """Insert expense items into DB."""
    with closing(sqlite3.connect(DB_PATH)) as conn:
        for item in items:
            conn.execute("""
                INSERT INTO expenses (store_name, date, item_name, quantity, price, total, payment_method)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                store_name,
                date,
                item.get("name"),
                item.get("quantity", 1),
                item.get("price", 0),
                total,
                payment_method
            ))
        conn.commit()

def fetch_all_expenses():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cursor = conn.execute("""
            SELECT store_name, date, item_name, quantity, price, total, payment_method
            FROM expenses ORDER BY id DESC
        """)
        return cursor.fetchall()
