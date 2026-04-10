import sqlite3

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

# Ensure directory exists
os.makedirs(os.path.join(BASE_DIR, "data/db"), exist_ok=True)

conn = sqlite3.connect("data/db/database.db")
cursor = conn.cursor()

# Enable foreign key support
cursor.execute("PRAGMA foreign_keys = ON")

# orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL UNIQUE,
    tier        TEXT    NOT NULL CHECK(tier IN ('Gold', 'Silver', 'Bronze'))
)
""")

# Orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT    NOT NULL,
    product       TEXT    NOT NULL,
    price         INTEGER NOT NULL CHECK(price >= 0),
    status        TEXT    NOT NULL CHECK(status IN ('Pending', 'Shipped', 'Delivered', 'Returned')),
    date          TEXT    NOT NULL,
    FOREIGN KEY (customer_name) REFERENCES customers(name)
)
""")

# Insert customers first
cursor.executemany(
    "INSERT OR IGNORE INTO customers (name, tier) VALUES (?, ?)",
    [
        ("Rahul", "Gold"),
        ("Amit", "Silver"),
        ("Sneha", "Gold"),
        ("Pooja", "Silver"),
    ],
)

# Insert orders
cursor.executemany(
    """
    INSERT OR IGNORE INTO orders (order_id, customer_name, product, price, status, date)
    VALUES (?, ?, ?, ?, ?, ?)
""",
    [
        (101, "Rahul", "Phone", 20000, "Delivered", "2026-03-28"),
        (102, "Amit", "Laptop", 55000, "Shipped", "2026-03-30"),
        (103, "Sneha", "Shoes", 3000, "Returned", "2026-03-29"),
        (104, "Pooja", "Headphones", 2000, "Pending", "2026-04-01"),
    ],
)

conn.commit()
conn.close()

print("Database created successfully!")
