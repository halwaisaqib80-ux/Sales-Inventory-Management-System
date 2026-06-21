import sqlite3

# Connect to database
conn = sqlite3.connect("sales_inventory.db")
cursor = conn.cursor()

# Function to add product
def add_product(name, category, stock, price):

    cursor.execute("""
    INSERT INTO products(name, category, stock, price)
    VALUES (?, ?, ?, ?)
    """, (name, category, stock, price))

    conn.commit()

    print("✅ Product added successfully!")

# Loop for multiple entries
while True:

    print("\n--- Add Product ---")

    name = input("Enter Product Name: ")
    category = input("Enter Category: ")

    stock = int(input("Enter Stock Quantity: "))

    price = float(input("Enter Product Price: "))

    add_product(name, category, stock, price)

    choice = input("Add another product? (y/n): ")

    if choice.lower() != "y":
        break

# Close connection
conn.close()

print("Database connection closed.")