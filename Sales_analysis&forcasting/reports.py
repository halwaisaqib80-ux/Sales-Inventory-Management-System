import sqlite3
import pandas as pd

conn = sqlite3.connect("sales_inventory.db")

# Load sales table
df = pd.read_sql_query("SELECT * FROM sales", conn)

print(df)

# Save CSV for Power BI
df.to_csv("sales_report.csv", index=False)

print("CSV Exported Successfully!")

conn.close()
import matplotlib.pyplot as plt

sales = df.groupby("product_name")["total"].sum()

sales.plot(kind="bar")

plt.title("Product Sales")
plt.xlabel("Products")
plt.ylabel("Revenue")

plt.show()