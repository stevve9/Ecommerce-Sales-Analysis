import pandas as pd
import matplotlib.pyplot as plt

# Supaya grafik lebih besar
plt.rcParams["figure.figsize"] = (12,6)


# Load Clean Dataset

print("="*30)
print("LOAD CLEAN DATASET")
print("="*30)

df = pd.read_excel("data/process/DataSales_Clean.xlsx")

print(df.head())

# Feature Engineering

df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month_name()
df["quarter"] = df["order_date"].dt.quarter

# KPI

print("="*60)
print("KPI")
print("="*60)

total_sales = df["sales"].sum()

total_profit = df["profit"].sum()

total_orders = df["order_id"].nunique()

total_customer = df["customer_id"].nunique()

average_sales = df["sales"].mean()

print(f"Total Sales      : ${total_sales:,.2f}")
print(f"Total Profit     : ${total_profit:,.2f}")
print(f"Total Orders     : {total_orders}")
print(f"Total Customers  : {total_customer}")
print(f"Average Sales    : ${average_sales:,.2f}")

# Sales by Category

sales_category = (
    df.groupby("category")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print(sales_category)

sales_category.plot(kind="bar")

plt.title("Sales by Category")
plt.ylabel("Sales")
plt.xlabel("Category")

plt.show()

# Profit by Category
profit_category = (
    df.groupby("category")["profit"]
    .sum()
    .sort_values(ascending=False)
)

print(profit_category)
profit_category.plot(kind="bar")

plt.title("Profit by Category")
plt.ylabel("Profit")

plt.show()

# Top 10 Products
top_product = (
    df.groupby("product_name")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_product)

top_product.plot(kind="bar")

plt.title("Top 10 Products")

plt.show()

# Sales by Region
sales_region = (
    df.groupby("region")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print(sales_region)

sales_region.plot(kind="bar")

plt.title("Sales by Region")

plt.show()

# Top 10 Customers
top_customer = (
    df.groupby("customer_name")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customer)

# Monthly Sales Trend
monthly_sales = (
    df.groupby(df["order_date"].dt.to_period("M"))["sales"]
    .sum()
)

print(monthly_sales)

monthly_sales.plot()

plt.title("Monthly Sales Trend")

plt.show()

# Discount Analysis
plt.scatter(df["discount"], df["profit"])

plt.title("Discount vs Profit")

plt.xlabel("Discount")

plt.ylabel("Profit")

plt.show()