import os
import mysql.connector
import csv

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("MYSQL_PASSWORD"),
    database="inventory_db"
)
cursor = conn.cursor()

def show_products():
    cursor.execute("SELECT * FROM products")
    print("\nID | Name | Category | Price | Stock")
    print("-" * 40)
    for row in cursor.fetchall():
        print(row[0], "|", row[1], "|", row[2], "|", row[3], "|", row[4])

def add_product():
    name = input("Product name: ")
    category = input("Category: ")
    price = input("Price: ")
    stock = input("Stock: ")
    sql = "INSERT INTO products (name, category, price, stock) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (name, category, price, stock))
    conn.commit()
    print("Product added successfully!")

def update_stock():
    show_products()
    product_id = input("\nEnter product ID to update: ")
    new_stock = input("Enter new stock: ")
    sql = "UPDATE products SET stock = %s WHERE id = %s"
    cursor.execute(sql, (new_stock, product_id))
    conn.commit()
    print("Stock updated successfully!")

def delete_product():
    show_products()
    product_id = input("\nEnter product ID to delete: ")
    confirm = input("Are you sure? Type yes to delete: ")
    if confirm.lower() == "yes":
        sql = "DELETE FROM products WHERE id = %s"
        cursor.execute(sql, (product_id,))
        conn.commit()
        print("Product deleted successfully!")
    else:
        print("Delete cancelled.")

def search_product():
    name = input("Enter product name to search: ")
    sql = "SELECT * FROM products WHERE name LIKE %s"
    cursor.execute(sql, ("%" + name + "%",))
    rows = cursor.fetchall()
    if rows:
        print("\nID | Name | Category | Price | Stock")
        print("-" * 40)
        for row in rows:
            print(row[0], "|", row[1], "|", row[2], "|", row[3], "|", row[4])
    else:
        print("No product found.")

def low_stock():
    cursor.execute("SELECT * FROM products WHERE stock < 30 ORDER BY stock ASC")
    rows = cursor.fetchall()
    if rows:
        print("\nLow stock products:")
        print("ID | Name | Category | Price | Stock")
        print("-" * 40)
        for row in rows:
            print(row[0], "|", row[1], "|", row[2], "|", row[3], "|", row[4])
    else:
        print("No low stock products. All good!")

def record_sale():
    show_products()
    product_id = input("\nEnter product ID sold: ")
    quantity = int(input("Quantity sold: "))
    cursor.execute("SELECT name, price, stock FROM products WHERE id = %s", (product_id,))
    product = cursor.fetchone()
    if not product:
        print("Product not found.")
        return
    name, price, stock = product
    if quantity > stock:
        print(f"Not enough stock. Only {stock} available.")
        return
    total = price * quantity
    cursor.execute("UPDATE products SET stock = stock - %s WHERE id = %s", (quantity, product_id))
    cursor.execute("INSERT INTO sales (product_id, quantity, total_amount, sale_date) VALUES (%s, %s, %s, CURDATE())",
                   (product_id, quantity, total))
    conn.commit()
    print(f"Sold {quantity} x {name} for Rs. {total}")

def view_sales():
    cursor.execute("""
        SELECT sales.id, products.name, sales.quantity, sales.total_amount, sales.sale_date
        FROM sales
        JOIN products ON sales.product_id = products.id
        ORDER BY sales.id DESC
    """)
    rows = cursor.fetchall()
    if rows:
        print("\nSale ID | Product | Qty | Total | Date")
        print("-" * 50)
        for row in rows:
            print(row[0], "|", row[1], "|", row[2], "|", row[3], "|", row[4])
    else:
        print("No sales yet.")

def sales_report():
    cursor.execute("SELECT COUNT(*), COALESCE(SUM(quantity),0), COALESCE(SUM(total_amount),0) FROM sales")
    total_sales, total_items, total_revenue = cursor.fetchone()
    print("\n--- Sales Report ---")
    print("Total sales:", total_sales)
    print("Total items sold:", total_items)
    print("Total revenue: Rs.", total_revenue)
    cursor.execute("""
        SELECT products.name, SUM(sales.quantity) AS qty, SUM(sales.total_amount) AS revenue
        FROM sales
        JOIN products ON sales.product_id = products.id
        GROUP BY products.name
        ORDER BY qty DESC
    """)
    rows = cursor.fetchall()
    if rows:
        print("\nProduct | Qty Sold | Revenue")
        print("-" * 40)
        for row in rows:
            print(row[0], "|", row[1], "|", row[2])
        print("\nBest seller:", rows[0][0])

def export_csv():
    cursor.execute("SELECT * FROM products")
    with open("products.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "name", "category", "price", "stock"])
        writer.writerows(cursor.fetchall())

    cursor.execute("""
        SELECT sales.id, products.name, sales.quantity, sales.total_amount, sales.sale_date
        FROM sales
        JOIN products ON sales.product_id = products.id
        ORDER BY sales.id
    """)
    with open("sales.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["sale_id", "product", "quantity", "total_amount", "sale_date"])
        writer.writerows(cursor.fetchall())

    print("Exported products.csv and sales.csv successfully!")

while True:
    print("\n1. View products")
    print("2. Add new product")
    print("3. Update stock")
    print("4. Delete product")
    print("5. Search product")
    print("6. Low stock alert")
    print("7. Record sale")
    print("8. View sales")
    print("9. Sales report")
    print("10. Export to CSV")
    print("11. Exit")
    choice = input("Enter number: ")

    if choice == "1":
        show_products()
    elif choice == "2":
        add_product()
    elif choice == "3":
        update_stock()
    elif choice == "4":
        delete_product()
    elif choice == "5":
        search_product()
    elif choice == "6":
        low_stock()
    elif choice == "7":
        record_sale()
    elif choice == "8":
        view_sales()
    elif choice == "9":
        sales_report()
    elif choice == "10":
        export_csv()
    elif choice == "11":
        print("Bye!")
        break
    else:
        print("Wrong number, enter 1 to 11")

conn.close()