from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Load Gold to Postgres") \
    .getOrCreate()

jdbc_url = "jdbc:postgresql://postgres:5432/ecommerce"

properties = {
    "user": "admin",
    "password": "admin",
    "driver": "org.postgresql.Driver"
}

# Read Gold Parquet
dim_customers = spark.read.parquet("gold/dim_customers")
dim_products = spark.read.parquet("gold/dim_products")
fact_orders = spark.read.parquet("gold/fact_orders")

# Write to Postgres
dim_customers.write.jdbc(jdbc_url, "dim_customers", mode="overwrite", properties=properties)
dim_products.write.jdbc(jdbc_url, "dim_products", mode="overwrite", properties=properties)
fact_orders.write.jdbc(jdbc_url, "fact_orders", mode="overwrite", properties=properties)

print("Data loaded into PostgreSQL successfully!")

spark.stop()