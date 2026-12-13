import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/retail_sales_analytics/data/raw/Online Retail.xlsx")
print("original dataset shape: ", df.shape)
print("\nfirst 5 rows: ", df.head(5))

df = df.drop_duplicates()  # remove duplicates
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]  # remove cancelled

# remove invalid quantities and prices
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# convert invoicedate into date time format
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"]*df["UnitPrice"]  # calculate revenue

# extract year and month
df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)

# create Processed folder
Path("/Users/yashjagtap/Desktop/ EDA-ANALYTICS/retail_sales_analytics/data/processed").mkdir(parents=True, exist_ok=True)

# save clean datset
df.to_csv("/Users/yashjagtap/Desktop/ EDA-ANALYTICS/retail_sales_analytics/data/processed/cleaned_retail.csv", index=False)

print("\nCleaned dataset shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())

print("\nCleaned dataset saved successfully!")
