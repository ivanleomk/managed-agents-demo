"""Tiny sample order-total helper used to demo Gemini Managed Agents PR reviews."""

import sqlite3


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, email TEXT UNIQUE, discount REAL DEFAULT 0.0)"
    )
    conn.commit()


def calculate_total(prices: list[float], tax_rate: float = 0.09) -> float:
    subtotal = sum(prices)
    return round(subtotal * (1 + tax_rate), 2)
