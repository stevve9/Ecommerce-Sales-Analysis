import pandas as pd
import os
# Load Dataset

print("="*30)
print("LOADING DATASET")
print("="*30)

df = pd.read_excel("data/DataSales.xlsx")

print("Dataset berhasil dibaca.\n")

# Copy Dataset

clean_df = df.copy()

# Rename Columns
print("="*30)
print("RENAME COLUMN")
print("="*30)

clean_df.columns = (
    clean_df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("-", "_")
    .str.replace("(", "", regex=False)
    .str.replace(")", "", regex=False)
)

print(clean_df.columns.tolist())

print("\n")

# Check for Missing Values

print("="*30)
print("CHECK MISSING VALUE")
print("="*30)

missing = clean_df.isnull().sum()

print(missing)

print("\n")

# Handle Missing Values (Jika Ada)
clean_df = clean_df.dropna()

print("Shape setelah menghapus missing value:")
print(clean_df.shape)

print("\n")

# Check for Duplicates
print("="*30)
print("CHECK DUPLICATE")
print("="*30)

duplicate = clean_df.duplicated().sum()

print(f"Jumlah duplicate : {duplicate}")

print("\n")

# Remove Duplicates (Jika Ada)
clean_df = clean_df.drop_duplicates()

print("Shape setelah menghapus duplicate:")
print(clean_df.shape)

print("\n")

# Convert Date
print("="*30)
print("CONVERT DATE")
print("="*30)

clean_df["order_date"] = pd.to_datetime(clean_df["order_date"])

clean_df["ship_date"] = pd.to_datetime(clean_df["ship_date"])

print(clean_df[["order_date","ship_date"]].dtypes)

print("\n")

# Check Data Types
print("="*30)
print("DATA TYPES")
print("="*30)

print(clean_df.dtypes)

print("\n")

# Check Negative Sales
print("="*30)
print("NEGATIVE SALES")
print("="*30)

negative_sales = clean_df[clean_df["sales"] < 0]

print(f"Jumlah : {len(negative_sales)}")

print("\n")

# Check Negative Profit
print("="*30)
print("NEGATIVE PROFIT")
print("="*30)

negative_profit = clean_df[clean_df["profit"] < 0]

print(f"Jumlah : {len(negative_profit)}")

print("\n")

# Check Discount
print("="*30)
print("DISCOUNT SUMMARY")
print("="*30)

print(clean_df["discount"].describe())

print("\n")

# Check Quantity
print("="*30)
print("QUANTITY SUMMARY")
print("="*30)

print(clean_df["quantity"].describe())

print("\n")

# Check Sales

print("="*30)
print("SALES SUMMARY")
print("="*30)

print(clean_df["sales"].describe())

print("\n")

# Check Profit
print("="*30)
print("PROFIT SUMMARY")
print("="*30)

print(clean_df["profit"].describe())

print("\n")

# Save Cleaned Dataset
output_path = "data/process/DataSales_Clean.xlsx"

# Membuat folder jika belum ada
os.makedirs("data/process", exist_ok=True)

clean_df.to_excel(
    output_path,
    index=False
)

print("="*30)
print("DATA CLEANING FINISHED")
print("="*30)

print(f"File berhasil disimpan di:\n{output_path}")