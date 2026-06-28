import sqlite3

conn = sqlite3.connect("water.db")
cursor = conn.cursor()

# Customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT UNIQUE NOT NULL,
    address TEXT,
    price REAL,
    pin TEXT
)
""")

# Transactions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    date TEXT,
    change_amount INTEGER,
    FOREIGN KEY(customer_id) REFERENCES customers(id)
)
""")

conn.commit()
conn.close()

print("Database updated successfully!")