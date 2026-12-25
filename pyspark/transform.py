from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

spark = SparkSession.builder.appName("InventoryPipeline").getOrCreate()

products = spark.read.csv("data/products.csv", header=True, inferSchema=True)
inventory = spark.read.csv("data/inventory.csv", header=True, inferSchema=True)

print("Products Schema:")
products.printSchema()

joined = products.join(inventory, on="Product_ID", how="inner")

result = joined.withColumn("Stock_Value", col("Price") * col("Stock")) \
               .withColumn("Stock_Status",
                   when(col("Stock") == 0, "Out of Stock")
                   .when(col("Stock") < 10, "Low Stock")
                   .otherwise("In Stock"))

print("Final Transformed Data:")
result.show()

print("Low / Out of Stock Products:")
result.filter(col("Stock_Status") != "In Stock").show()

from pyspark.sql.functions import col, when, sum, count

print("Category-wise Summary:")
result.groupBy("Category").agg(
    count("Product_ID").alias("Total_Products"),
    sum("Stock").alias("Total_Stock"),
    sum("Stock_Value").alias("Total_Stock_Value")
).show()

print("Warehouse-wise Summary:")
result.groupBy("Warehouse_ID").agg(
    count("Product_ID").alias("Total_Products"),
    sum("Stock").alias("Total_Stock")
).show()

spark.stop()