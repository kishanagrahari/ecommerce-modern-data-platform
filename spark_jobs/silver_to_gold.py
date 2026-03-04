from pyspark.sql import SparkSession
from pyspark.sql.functions import col, current_date

spark = SparkSession.builder \
    .appName("Silver to Gold") \
    .getOrCreate()

# Read Silver Data
customers = spark.read.parquet("silver/customers")
products = spark.read.parquet("silver/products")
orders = spark.read.parquet("silver/orders")

# Join Orders with Products to calculate revenue
fact_orders = orders.join(products, "product_id") \
    .withColumn("total_amount", col("quantity") * col("price")) \
    .select(
        "order_id",
        "customer_id",
        "product_id",
        "quantity",
        "price",
        "total_amount",
        "order_date"
    )

# Create Dimension Tables
dim_customers = customers.select(
    "customer_id",
    "name",
    "email",
    "address",
    current_date().alias("record_date")
)

dim_products = products.select(
    "product_id",
    "product_name",
    "category",
    "price"
)

# Write Gold Layer
fact_orders.write.mode("overwrite").parquet("gold/fact_orders")
dim_customers.write.mode("overwrite").parquet("gold/dim_customers")
dim_products.write.mode("overwrite").parquet("gold/dim_products")

print("Silver to Gold transformation completed!")

spark.stop()