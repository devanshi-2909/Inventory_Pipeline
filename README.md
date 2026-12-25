# Inventory Pipeline

A small ETL pipeline built with MySQL and Python.

## What it does
- Stores products and sales in MySQL
- Exports data to CSV files using Python
- Analyses sales using Pandas
- Creates a bar chart using Matplotlib
- Loads the final sales summary back into MySQL

## Files
- inventory.py - menu app to add products, make sales and export CSV
- analysis.py - Pandas analysis, report and chart
- load_report.py - loads sales_report.csv into MySQL table sales_summary
- sql/ - SQL queries used in the project

## How to run
1. Create the inventory_db database and tables in MySQL
2. Install packages: pip install -r requirements.txt
3. Run: python inventory.py and press 10 to export CSV
4. Run: python analysis.py
5. Run: python load_report.py