# E-commerce Sales ETL Pipeline

An end-to-end E-commerce Sales ETL Pipeline built using Python, Pandas, and Google BigQuery.

## Project Overview

This project extracts retail transaction data from an Excel dataset, cleans and transforms it using Python and Pandas, and loads the processed data into Google BigQuery for SQL-based analysis.

## Technologies Used

- Python
- Pandas
- Google BigQuery
- BigQuery SQL
- Google Cloud CLI
- PyArrow
- Git & GitHub

## Dataset

**Source:** UCI Online Retail Dataset

- Original Records: 541,909
- Records After Cleaning: 536,641
- Original Columns: 8
- Final Columns: 11

## Project Structure

```text
ecommerce-sales-etl/
│
├── src/
│   ├── inspect_data.py
│   ├── transform_data.py
│   └── load_data.py
│
├── .gitignore
└── README.md
```

## ETL Process

### 1. Extract
- Read Excel dataset using Pandas.
- Inspect columns, data types, missing values, and duplicates.

### 2. Transform
- Remove duplicate records.
- Handle missing values.
- Convert data types.
- Identify cancellation invoices.
- Classify transactions into Sale, Return, Cancellation, and Adjustment.
- Calculate total transaction amounts.

### 3. Load
- Connect Python to Google BigQuery.
- Define table schema.
- Load transformed data into BigQuery.
- Verify loaded records.

## BigQuery Details

**Project ID:** `ecommerce-sales-etl-518910`

**Dataset:** `ecommerce_dataset`

**Table:** `online_retail`

**Total Loaded Records:** 536,641

## SQL Analysis

Performed SQL analysis using BigQuery:

- Overall business summary
- Transaction type analysis
- Country-wise sales
- Monthly sales trends
- Top-selling products
- Top customers
- Average Order Value (AOV)
- Daily sales trends
- Cancellation analysis
- Return analysis
- Data quality checks
- Duplicate verification

## How to Run

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install required packages:

```bash
pip install pandas openpyxl google-cloud-bigquery pyarrow
```

4. Download the UCI Online Retail dataset and place `Online Retail.xlsx` inside the `data/` folder.
5. Configure Google Cloud authentication:

```bash
gcloud auth application-default login
```

6. Run the ETL scripts from the project root:

```bash
python src/inspect_data.py
python src/load_data.py
```

**Note:** A Google Cloud project with BigQuery access is required.

## Author

Muhammad Amjad Ali

GitHub: https://github.com/muhammad-amjad-311
