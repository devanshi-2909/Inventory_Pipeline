# Inventory Pipeline

A data engineering project that manages product inventory and sales using Python and MySQL, with data analysis, reporting, and a visual dashboard.

![Dashboard](dashboard.png)

## Features

- View, add, update, delete, and search products
- Low stock alerts for products below 30 units
- Record sales with automatic stock deduction
- Sales report with total revenue and best-selling product
- Export products and sales data to CSV
- Data analysis and charts using Pandas and Matplotlib
- PySpark transformation script for large-scale data processing

## Tech Stack

- **Python** - core application and data processing
- **MySQL** - inventory and sales database
- **Pandas** - data analysis and reporting
- **Matplotlib** - sales charts and dashboard
- **PySpark** - distributed data transformation
- **Git & GitHub** - version control

## Project Structure

- **inventory.py** - Main inventory management application
- **analysis.py** - Data analysis using Pandas
- **dashboard.py** - Dashboard generation
- **dashboard.png** - Dashboard output
- **load_report.py** - Report loading script
- **data/** - Source CSV data
- **python/** - Data extraction scripts
- **pyspark/** - PySpark transformation
- **products.csv** - Exported products data
- **sales.csv** - Exported sales data
- **requirements.txt** - Python dependencies

## How to Run

1. Install dependencies: `pip install -r requirements.txt`
2. Set your MySQL password: `$env:MYSQL_PASSWORD="your_password"`
3. Run the application: `python inventory.py`

## Dashboard

The dashboard shows key inventory metrics, stock levels, and sales performance in a single view.

![Sales Chart](sales_chart.png)