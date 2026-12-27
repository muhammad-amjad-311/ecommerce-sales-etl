import pandas as pd
from google.cloud import bigquery
from transform_data import transform_data

PROJECT_ID = "ecommerce-sales-etl-518910"
DATASET_ID = "ecommerce_dataset"
TABLE_ID = "online_retail"


def load_data():

    # Step 1: Transform Dataset
    df = transform_data()

    # Step 2: Convert Text Columns to String
    text_columns = [
        "InvoiceNo",
        "StockCode",
        "Description",
        "Country",
        "TransactionType"
    ]

    for column in text_columns:
        df[column] = df[column].astype(str)

    # Step 3: Connect to BigQuery
    client = bigquery.Client(project=PROJECT_ID)

    # Step 4: Define BigQuery Table
    table_id = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

    # Step 5: Define Table Schema
    job_config = bigquery.LoadJobConfig(
        schema=[
            bigquery.SchemaField("InvoiceNo", "STRING"),
            bigquery.SchemaField("StockCode", "STRING"),
            bigquery.SchemaField("Description", "STRING"),
            bigquery.SchemaField("Quantity", "INT64"),
            bigquery.SchemaField("InvoiceDate", "DATETIME"),
            bigquery.SchemaField("UnitPrice", "FLOAT64"),
            bigquery.SchemaField("CustomerID", "INT64"),
            bigquery.SchemaField("Country", "STRING"),
            bigquery.SchemaField("IsCancellation", "BOOL"),
            bigquery.SchemaField("TransactionType", "STRING"),
            bigquery.SchemaField("TotalAmount", "FLOAT64"),
        ],
        write_disposition="WRITE_TRUNCATE",
    )

    # Step 6: Load Data into BigQuery
    job = client.load_table_from_dataframe(
        df,
        table_id,
        job_config=job_config
    )

    job.result()

    # Step 7: Verify Loaded Records
    table = client.get_table(table_id)

    print("\nData Successfully Loaded into BigQuery!")
    print("Table:", table_id)
    print("Total Rows:", table.num_rows)


if __name__ == "__main__":
    load_data()