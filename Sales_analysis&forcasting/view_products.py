import sqlite3
import pandas as pd

conn = sqlite3.connect("sales_inventory.db")

df = pd.read_sql("SELECT * FROM products", conn)

print(df)

conn.close()