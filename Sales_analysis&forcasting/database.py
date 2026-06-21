import sqlite3

conn = sqlite3.connect("sales_inventory.db")
cursor = conn.cursor()

# PRODUCTS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    stock INTEGER,
    price REAL
)
""")

# SALES TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales(
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    quantity INTEGER,
    total REAL,
    date TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully!")