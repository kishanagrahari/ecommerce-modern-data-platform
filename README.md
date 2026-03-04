# 🛒 E-Commerce Modern Data Platform

## 📌 Overview

This project demonstrates an end-to-end modern data engineering pipeline for an e-commerce system using:

- Apache Spark
- PostgreSQL
- Docker
- Medallion Architecture (Bronze → Silver → Gold)
- Star Schema Data Modeling

The platform simulates a production-style data workflow including ingestion, transformation, and warehouse loading.

---

## 🏗 Architecture

### Data Flow

1. Synthetic data generation (Customers, Products, Orders)
2. Bronze Layer → Raw CSV storage
3. Silver Layer → Cleaned & validated Parquet
4. Gold Layer → Star Schema modeling
5. Load into PostgreSQL warehouse
6. Analytical SQL queries

---

## 🧱 Tech Stack

| Layer | Technology |
|--------|------------|
| Ingestion | Python |
| Processing | Apache Spark |
| Storage | Parquet |
| Warehouse | PostgreSQL |
| Orchestration | Docker |
| Modeling | Star Schema |

---

## ⭐ Data Model

### Fact Table
- `fact_orders`

### Dimension Tables
- `dim_customers`
- `dim_products`

---

## 🚀 How To Run

### 1️⃣ Start Infrastructure
```bash
docker compose up -d

2️⃣ Generate Raw Data
python3 ingestion/generate_data.py

3️⃣ Bronze → Silver
docker exec -it ecommerce_spark /bin/bash
/opt/spark/bin/spark-submit spark_jobs/bronze_to_silver.py

4️⃣ Silver → Gold
/opt/spark/bin/spark-submit spark_jobs/silver_to_gold.py

5️⃣ Load to PostgreSQL
/opt/spark/bin/spark-submit spark_jobs/load_to_postgres.py

📊 Example Analytical Query
SELECT category, SUM(total_amount)
FROM fact_orders f
JOIN dim_products p
ON f.product_id = p.product_id
GROUP BY category;


🎯 Key Engineering Concepts Demonstrated

Medallion Architecture

Spark Data Processing

Star Schema Modelling

JDBC Integration

Containerized Infrastructure

Layered Data Design


📈 Future Improvements

Incremental loading

SCD Type 2 implementation

Airflow orchestration

Streaming ingestion via Kafka

CI/CD integration
