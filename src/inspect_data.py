import pandas as pd

df = pd.read_excel("data/Online Retail.xlsx")

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nNegative Quantity:")
print((df["Quantity"] < 0).sum())

print("\nZero or Negative UnitPrice:")
print((df["UnitPrice"] <= 0).sum())

print("\nCancellation Invoices:")
print(df["InvoiceNo"].astype(str).str.startswith("C").sum())


print("\nInvoice Number Examples:")
print(df["InvoiceNo"].head(10).tolist())

print("\nCancellation Examples:")
print(df[df["InvoiceNo"].astype(str).str.startswith("C")].head())