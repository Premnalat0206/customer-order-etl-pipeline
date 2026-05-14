# Customer Orders ETL Pipeline

## Project Overview

PySpark-based ETL pipeline for processing
customer orders and customer master data.

## Features

- Multi-source ingestion
- Data standardization
- Duplicate removal
- Validation layer
- Customer revenue analytics
- City-level sales analytics
- Invalid record handling
- Parquet output generation

## Tech Stack

- Python
- PySpark
- Git
- Parquet

## Project Structure

customer_order_etl/
│
├── config/
│   ├── __init__.py
│   └── config.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── bad_records/
│
├── logs/
│
├── output/
│
├── src/
│   ├── __init__.py
│   ├── ingestion.py
│   ├── logger.py
│   ├── main.py
│   ├── transformation.py
│   ├── utils.py
│   └── validation.py
│
├── requirements.txt
├── README.md
└── .gitignore

## Pipeline Flow

Read Data
→ Standardize
→ Validate
→ Join
→ Aggregate
→ Write Outputs

## Outputs

- customer_sales
- city_summary
- invalid_records