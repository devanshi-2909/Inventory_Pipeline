
import pandas as pd

products = pd.read_csv("data/products.csv")
suppliers = pd.read_csv("data/suppliers.csv")
inventory = pd.read_csv("data/inventory.csv")
movements = pd.read_csv("data/stock_movement.csv")

print("PRODUCTS")
print(products)

print("SUPPLIERS")
print(suppliers)

print("INVENTORY")
print(inventory)

print("STOCK MOVEMENTS")
print(movements)

print("\n--- DATA QUALITY CHECKS ---")

print("Product Missing Values:")
print(products.isnull().sum())

print("Product Duplicates:")
print(products.duplicated().sum())

print("Total Products:", len(products))

print("Supplier Missing Values:")
print(suppliers.isnull().sum())

print("Supplier Duplicates:")
print(suppliers.duplicated().sum())

print("Total Suppliers:", len(suppliers))

print("\nInventory Missing Values:")
print(inventory.isnull().sum())
print("Inventory Duplicates:", inventory.duplicated().sum())
print("Total Inventory Records:", len(inventory))

print("\nMovements Missing Values:")
print(movements.isnull().sum())
print("Movements Duplicates:", movements.duplicated().sum())
print("Total Movements:", len(movements))
