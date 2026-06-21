
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from datetime import datetime

# DATABASE CONNECTION
conn = sqlite3.connect(
    "sales_inventory.db",
    check_same_thread=False
)

cursor = conn.cursor()

# PAGE TITLE
st.title("Sales & Inventory Management System")

# SIDEBAR MENU
menu = [
    "Dashboard",
    "Add Product",
    "View Inventory",
    "Update Product",
    "Delete Product",
    "Generate Bill",
    "View Sales"
]

choice = st.sidebar.selectbox("Menu", menu)

# =========================
# DASHBOARD
# =========================

if choice == "Dashboard":

    st.header("Business Dashboard")

    total_products = cursor.execute(
        "SELECT COUNT(*) FROM products"
    ).fetchone()[0]

    total_revenue = cursor.execute(
        "SELECT SUM(total) FROM sales"
    ).fetchone()[0] or 0

    total_sales = cursor.execute(
        "SELECT COUNT(*) FROM sales"
    ).fetchone()[0]

    inventory_value = cursor.execute(
        "SELECT SUM(stock * price) FROM products"
    ).fetchone()[0] or 0

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    col1.metric("Products", total_products)
    col2.metric("Revenue", f"₹{total_revenue:,.2f}")
    col3.metric("Sales", total_sales)
    col4.metric("Inventory Value", f"₹{inventory_value:,.2f}")

    st.divider()

    low_stock = pd.read_sql("""
    SELECT *
    FROM products
    WHERE stock < 5
    """, conn)

    if not low_stock.empty:
        st.warning("⚠ Low Stock Products")
        st.dataframe(low_stock)

    revenue_df = pd.read_sql("""
    SELECT product_name,
           SUM(total) AS revenue
    FROM sales
    GROUP BY product_name
    """, conn)

    if not revenue_df.empty:

        fig = px.bar(
            revenue_df,
            x="product_name",
            y="revenue",
            title="Revenue By Product"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    trend_df = pd.read_sql("""
    SELECT date,
           SUM(total) AS revenue
    FROM sales
    GROUP BY date
    ORDER BY date
    """, conn)

    if not trend_df.empty:

        fig2 = px.line(
            trend_df,
            x="date",
            y="revenue",
            title="Sales Trend"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

# =========================
# ADD PRODUCT
# =========================

elif choice == "Add Product":

    st.header("Add Product")

    name = st.text_input("Product Name")
    category = st.selectbox(
    "Category",
    [
        "Electronics",
        "Furniture",
        "Clothing",
        "Food",
        "Books",
        "Stationery",
        "Sports",
        "Other"
    ]
)

    stock = st.number_input(
        "Stock Quantity",
        min_value=0,
        step=1
    )

    price = st.number_input(
        "Price",
        min_value=0.0
    )

    if st.button("Add Product"):

        try:

            cursor.execute("""
            INSERT INTO products(
                name,
                category,
                stock,
                price
            )
            VALUES (?, ?, ?, ?)
            """, (
                name,
                category,
                stock,
                price
            ))

            conn.commit()

            st.success(
                "Product Added Successfully!"
            )

        except:
            st.error(
                "Product already exists!"
            )

# =========================
# VIEW INVENTORY
# =========================

elif choice == "View Inventory":

    st.header("Inventory")

    df = pd.read_sql("""
    SELECT *
    FROM products
    """, conn)

    st.dataframe(
        df,
        use_container_width=True
    )

# =========================
# UPDATE PRODUCT
# =========================

elif choice == "Update Product":

    st.header("Update Product")

    products = pd.read_sql("""
    SELECT *
    FROM products
    """, conn)

    if not products.empty:

        selected_product = st.selectbox(
            "Select Product",
            products["name"]
        )

        product_row = products[
            products["name"] ==
            selected_product
        ].iloc[0]

        new_stock = st.number_input(
            "New Stock",
            value=int(product_row["stock"])
        )

        new_price = st.number_input(
            "New Price",
            value=float(product_row["price"])
        )

        if st.button("Update Product"):

            cursor.execute("""
            UPDATE products
            SET stock=?,
                price=?
            WHERE name=?
            """, (
                new_stock,
                new_price,
                selected_product
            ))

            conn.commit()

            st.success(
                "Product Updated!"
            )

# =========================
# DELETE PRODUCT
# =========================

elif choice == "Delete Product":

    st.header("Delete Product")

    products = pd.read_sql("""
    SELECT product_id,
           name
    FROM products
    """, conn)

    st.dataframe(products)

    if not products.empty:

        selected_product = st.selectbox(
            "Select Product To Delete",
            products["name"]
        )

        if st.button("Delete Product"):

            cursor.execute("""
            DELETE FROM products
            WHERE name=?
            """, (selected_product,))

            conn.commit()

            st.success(
                f"{selected_product} deleted!"
            )

# =========================
# GENERATE BILL
# =========================

elif choice == "Generate Bill":

    st.header("Generate Bill")

    products_df = pd.read_sql("""
    SELECT name
    FROM products
    """, conn)

    product_list = products_df[
        "name"
    ].tolist()

    if len(product_list) > 0:

        product_name = st.selectbox(
            "Select Product",
            product_list
        )

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1
        )

        if st.button("Generate Bill"):

            cursor.execute("""
            SELECT stock,
                   price
            FROM products
            WHERE name=?
            """, (
                product_name,
            ))

            product = cursor.fetchone()

            if product:

                stock = product[0]
                price = product[1]

                if stock >= quantity:

                    total = quantity * price

                    new_stock = stock - quantity

                    cursor.execute("""
                    UPDATE products
                    SET stock=?
                    WHERE name=?
                    """, (
                        new_stock,
                        product_name
                    ))

                    cursor.execute("""
                    INSERT INTO sales(
                        product_name,
                        quantity,
                        total,
                        date
                    )
                    VALUES (?, ?, ?, ?)
                    """, (
                        product_name,
                        quantity,
                        total,
                        datetime.now().strftime(
                            "%Y-%m-%d"
                        )
                    ))

                    conn.commit()

                    st.success(
                        "Bill Generated Successfully!"
                    )

                    st.subheader(
                        "Bill Summary"
                    )

                    st.info(
                        f'''
Product : {product_name}

Quantity : {quantity}

Price : ₹{price}

Total : ₹{total}
'''
                    )

                else:
                    st.error(
                        "Insufficient Stock"
                    )

# =========================
# VIEW SALES
# =========================

elif choice == "View Sales":

    st.header("Sales Data")

    sales_df = pd.read_sql("""
    SELECT *
    FROM sales
    """, conn)

    st.dataframe(
        sales_df,
        use_container_width=True
    )
