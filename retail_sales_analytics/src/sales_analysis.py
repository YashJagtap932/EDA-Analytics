import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

df = pd.read_csv(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/retail_sales_analytics/data/processed/cleaned_retail.csv")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("Dataset shape:", df.shape)
print("\nDataset Info:")
print(df.info())
print("\nStatistical Summary:")
print(df.describe())

# KEY BUSINESS MATRICS

total_revenue = df["Revenue"].sum()
total_transactions = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()
total_products = df["StockCode"].nunique()

print("\n---BUSINESS METRICS---")
print("Total Revenue Is ", total_revenue)
print("Total Transactions are ", total_transactions)
print("Total Customers are ", total_customers)
print("Total Products are ", total_products)

# MONTHLY SALES

monthly_sales = (
    df.groupby("YearMonth")["Revenue"]
    .sum()
    .sort_index()
)

print("\nMonthly Revenue:")
print(monthly_sales)

plt.figure(figsize=(12, 8))
monthly_sales.plot(marker='o')
plt.title("Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/retail_sales_analytics/visualisations/monthly_sales.png")
plt.show()

# TOP 10 PRODUCTS

top_products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print("Top 10 Products by Revenue: ")
print(top_products)

plt.figure(figsize=(12, 8))
sns.barplot(
    x=top_products.values,
    y=top_products.index
)
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/retail_sales_analytics/visualisations/top_products.png")
plt.show()

# COUNTRYWISE SALES REVENUE

country_sales = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print("Top 10 Countries by Revenue: ")
print(country_sales)

plt.figure(figsize=(12, 8))
sns.barplot(
    x=country_sales.values,
    y=country_sales.index
)
plt.title("Top 10 Countries By Revenue")
plt.xlabel("Revenue")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/retail_sales_analytics/visualisations/country_sales.png")
plt.show()
