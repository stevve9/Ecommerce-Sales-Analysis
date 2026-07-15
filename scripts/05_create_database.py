import pandas as pd
import sqlite3

print("="*60)
print("CREATE SQLITE DATABASE")
print("="*60)

# Load dataset hasil feature engineering
df = pd.read_excel(
    "data/process/DataSales_Featured.xlsx"
)

# Membuat koneksi database
conn = sqlite3.connect("database/ecommerce.db")

# Menyimpan ke database
df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Database berhasil dibuat!")