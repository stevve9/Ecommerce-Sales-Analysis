import pandas as pd


# Load Dataset
df = pd.read_excel("data/DataSales.xlsx")

print("="*30)
print("FIRST 5 ROWS")
print("="*30)
print(df.head())

print("\n")

# Shape

print("="*30)
print("DATASET SHAPE")
print("="*30)
print(df.shape)

print("\n")

# Columns
print("="*30)
print("COLUMN NAMES")
print("="*30)
print(df.columns.tolist())

print("\n")

# Data Types
print("="*30)
print("DATA TYPES")
print("="*30)
print(df.info())

print("\n")

#Descriptive Statistics
print("="*30)
print("DESCRIPTIVE STATISTICS")
print("="*30)
print(df.describe())

print("\n")

# Missing Values
print("="*30)
print("MISSING VALUE")
print("="*30)
print(df.isnull().sum())

print("\n")

# Duplicate 
print("="*30)
print("DUPLICATE")
print("="*30)
print(df.duplicated().sum())

