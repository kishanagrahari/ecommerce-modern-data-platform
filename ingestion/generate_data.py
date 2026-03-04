import pandas as pd
import random
from faker import Faker
from datetime import datetime

fake = Faker()

# Generate Customers
customers = []
for i in range(1, 101):
    customers.append({
        "customer_id": i,
        "name": fake.name(),
        "email": fake.email(),
        "address": fake.address().replace("\n", ", "),
        "created_at": datetime.now()
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv("bronze/raw_data/customers.csv", index=False)


# Generate Products
products = []
for i in range(1, 51):
    products.append({
        "product_id": i,
        "product_name": fake.word().capitalize(),
        "category": random.choice(["Electronics", "Clothing", "Books", "Home"]),
        "price": round(random.uniform(10, 500), 2)
    })

products_df = pd.DataFrame(products)
products_df.to_csv("bronze/raw_data/products.csv", index=False)


# Generate Orders
orders = []
for i in range(1, 501):
    orders.append({
        "order_id": i,
        "customer_id": random.randint(1, 100),
        "product_id": random.randint(1, 50),
        "quantity": random.randint(1, 5),
        "order_date": datetime.now()
    })

orders_df = pd.DataFrame(orders)
orders_df.to_csv("bronze/raw_data/orders.csv", index=False)

print("Data generated successfully!")