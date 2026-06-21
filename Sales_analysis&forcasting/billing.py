import sqlite3
from datetime import datetime

conn = sqlite3.connect("sales_inventory.db")
cursor = conn.cursor()

def generate_bill(product_name, quantity):

    cursor.execute("""
    SELECT stock, price FROM products
    WHERE name=?
    """, (product_name,))

    product = cursor.fetchone()

    if product:

        stock = product[0]
        price = product[1]

        if stock >= quantity:

            total = quantity * price

            new_stock = stock - quantity

            # Update stock
            cursor.execute("""
            UPDATE products
            SET stock=?
            WHERE name=?
            """, (new_stock, product_name))

            # Insert into sales table
            cursor.execute("""
            INSERT INTO sales(product_name, quantity, total, date)
            VALUES (?, ?, ?, ?)
            """, (
                product_name,
                quantity,
                total,
                datetime.now().strftime("%Y-%m-%d")
            ))

            conn.commit()

            print("Bill Generated")
            print("Total Amount:", total)

        else:
            print("Insufficient stock")

    else:
        print("Product not found")

generate_bill("Laptop", 2)

conn.close()