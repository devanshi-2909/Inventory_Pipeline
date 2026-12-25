import pandas as pd
import mysql.connector

report = pd.read_csv("sales_report.csv")
print(report)

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="inventory_db"
)
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS sales_summary")
cursor.execute("""
    CREATE TABLE sales_summary (
        product VARCHAR(100),
        total_quantity INT,
        total_revenue DECIMAL(10,2)
    )
""")

for _, row in report.iterrows():
    cursor.execute(
        "INSERT INTO sales_summary (product, total_quantity, total_revenue) VALUES (%s, %s, %s)",
        (row["product"], int(row["total_quantity"]), float(row["total_revenue"]))
    )

conn.commit()
print("Loaded into MySQL table: sales_summary")
conn.close()