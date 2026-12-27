
import pandas as pd

def transform_data():

    # Step 1: Read Dataset
    df = pd.read_excel("data/Online Retail.xlsx")

    # Step 2: Remove Duplicate Records
    df = df.drop_duplicates()

    # Step 3: Convert InvoiceNo to String
    df["InvoiceNo"] = df["InvoiceNo"].astype(str)

    # Step 4: Identify Cancellation Invoices
    df["IsCancellation"] = df["InvoiceNo"].str.startswith("C")

    # Step 5: Convert CustomerID to Nullable Integer
    df["CustomerID"] = df["CustomerID"].astype("Int64")

    # Step 6: Handle Missing Values
    df["Description"] = df["Description"].fillna("Unknown")
    df["CustomerID"] = df["CustomerID"].fillna(-1)

    # Step 7: Check Missing Values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Step 8: Check Data Types
    print("\nData Types:")
    print(df.dtypes)

    # Step 9: Check Duplicate Records
    print("\nDuplicate Rows:", df.duplicated().sum())

    # Step 10: Analyze Negative Quantities and Cancellations
    print("\nNegative Quantity Records:")
    print((df["Quantity"] < 0).sum())

    print("\nNegative Quantity Without Cancellation:")
    print(((df["Quantity"] < 0) & (~df["IsCancellation"])).sum())

    print("\nCancellation With Positive Quantity:")
    print((df["IsCancellation"] & (df["Quantity"] > 0)).sum())

    # Step 11: Analyze UnitPrice Values
    print("\nZero UnitPrice Records:")
    print((df["UnitPrice"] == 0).sum())

    print("\nNegative UnitPrice Records:")
    print((df["UnitPrice"] < 0).sum())

    print("\nMinimum UnitPrice:")
    print(df["UnitPrice"].min())

    print("\nMaximum UnitPrice:")
    print(df["UnitPrice"].max())

    # Step 12: Inspect Invalid UnitPrice Records
    print("\nNegative UnitPrice Records:")
    print(df[df["UnitPrice"] < 0][
        ["InvoiceNo", "StockCode", "Description", "Quantity", "UnitPrice"]
    ])

    print("\nZero UnitPrice Examples:")
    print(df[df["UnitPrice"] == 0][
        ["InvoiceNo", "StockCode", "Description", "Quantity", "UnitPrice"]
    ].head(10))

    # Step 13: Classify Transactions
    df["TransactionType"] = "Sale"

    df.loc[df["Quantity"] < 0, "TransactionType"] = "Return"
    df.loc[df["IsCancellation"], "TransactionType"] = "Cancellation"
    df.loc[df["InvoiceNo"].str.startswith("A"), "TransactionType"] = "Adjustment"

    # Step 14: Calculate Total Transaction Amount
    df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

    # Step 15: Display Transaction Classification
    print("\nTransaction Type Summary:")
    print(df["TransactionType"].value_counts())

    # Step 16: Analyze Return Transactions
    returns = df[df["TransactionType"] == "Return"]

    print("\nReturn Transaction Examples:")
    print(returns[["InvoiceNo", "Quantity", "UnitPrice", "TotalAmount"]].head(10))

    print("\nReturn Records With Non-Zero UnitPrice:")
    print((returns["UnitPrice"] != 0).sum())

    print("\nTotal Return Quantity:")
    print(returns["Quantity"].sum())

    print("\nTotal Return Amount:")
    print(returns["TotalAmount"].sum())

    # Step 17: Analyze Sales Amount
    print("\nTotal Sales Amount:")
    print(df.loc[df["TransactionType"] == "Sale", "TotalAmount"].sum())

    # Step 18: Display Final Transformation Summary
    print("\nOriginal Records: 541909")
    print("After Removing Duplicates:", len(df))
    print("Cancellation Records:", df["IsCancellation"].sum())
    print("Normal Records:", (~df["IsCancellation"]).sum())

    print("\nFinal Dataset Shape:", df.shape)

    return df


if __name__ == "__main__":
    transform_data()
