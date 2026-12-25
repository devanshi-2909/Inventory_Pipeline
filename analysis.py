import pandas as pd
import matplotlib.pyplot as plt

products = pd.read_csv("products.csv")
sales = pd.read_csv("sales.csv")

print("--- Products ---")
print(products)

print("\n--- Sales ---")
print(sales)

total_revenue = sales["total_amount"].sum()
print("\n--- Total Revenue ---")
print("Rs.", total_revenue)

print("\n--- Category wise stock ---")
print(products.groupby("category")["stock"].sum())

product_sales = sales.groupby("product")["quantity"].sum()
print("\n--- Product wise sales ---")
print(product_sales)

# Save report to CSV
report = sales.groupby("product").agg(
    total_quantity=("quantity", "sum"),
    total_revenue=("total_amount", "sum")
).reset_index()

report.to_csv("sales_report.csv", index=False)
print("\nSaved sales_report.csv")

# Make chart
product_sales.plot(kind="bar", color="skyblue")
plt.title("Product Wise Sales")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.tight_layout()
plt.savefig("sales_chart.png")
print("Saved sales_chart.png")