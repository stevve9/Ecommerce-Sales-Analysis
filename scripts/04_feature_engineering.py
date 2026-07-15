import pandas as pd

print("="*30)
print("FEATURE ENGINEERING")
print("="*30)

df = pd.read_excel("data/process/DataSales_Clean.xlsx")

print(df.head())

df["year"] = df["order_date"].dt.year
df["month_number"] = df["order_date"].dt.month
df["month_name"] = df["order_date"].dt.month_name()
df["quarter"] = df["order_date"].dt.quarter
df["day_name"] = df["order_date"].dt.day_name()

df["shipping_days"] = (
    df["ship_date"] - df["order_date"]
).dt.days

df["profit_margin"] = (
    df["profit"] / df["sales"]
) * 100


def order_size(sales):

    if sales < 100:
        return "Small"

    elif sales < 500:
        return "Medium"

    else:
        return "Large"


df["order_size"] = df["sales"].apply(order_size)

def discount_level(discount):

    if discount == 0:
        return "No Discount"

    elif discount <= 0.2:
        return "Low"

    elif discount <= 0.5:
        return "Medium"

    else:
        return "High"


df["discount_level"] = df["discount"].apply(discount_level)

df["profit_status"] = df["profit"].apply(
    lambda x: "Profit" if x >= 0 else "Loss"
)

df["sales_per_quantity"] = (
    df["sales"] / df["quantity"]
)

output_path = "data/process/DataSales_Featured.xlsx"

df.to_excel(
    output_path,
    index=False
)

print("Feature Engineering selesai.")
print(f"Dataset disimpan di {output_path}")