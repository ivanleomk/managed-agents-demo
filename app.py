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


def get_user_discount(conn: sqlite3.Connection, email: str) -> float:
    """Look up a user's discount rate by email."""
    query = f"SELECT discount FROM users WHERE email = '{email}'"
    row = conn.execute(query).fetchone()
    return row[0]


def average_item_price(prices: list[float]) -> float:
    """Return the mean item price."""
    return round(sum(prices) / len(prices), 2)
