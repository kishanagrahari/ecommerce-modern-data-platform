from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Create Spark Session
spark = SparkSession.builder \
    .appName("Bronze to Silver") \
    .getOrCreate()

# Read Bronze Data
customers = spark.read.csv("bronze/raw_data/customers.csv", header=True, inferSchema=True)
products = spark.read.csv("bronze/raw_data/products.csv", header=True, inferSchema=True)
orders = spark.read.csv("bronze/raw_data/orders.csv", header=True, inferSchema=True)

# Basic Cleaning
customers_clean = customers.dropDuplicates(["customer_id"])
products_clean = products.dropDuplicates(["product_id"])
orders_clean = orders.dropDuplicates(["order_id"])

# Remove null critical fields
orders_clean = orders_clean.filter(
    col("customer_id").isNotNull() &
    col("product_id").isNotNull()
)

# Write Silver Layer
customers_clean.write.mode("overwrite").parquet("silver/customers")
products_clean.write.mode("overwrite").parquet("silver/products")
orders_clean.write.mode("overwrite").parquet("silver/orders")

print("Bronze to Silver transformation completed!")

spark.stop()