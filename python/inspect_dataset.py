
import pandas as pd
from pathlib import Path

# Locate the RetailIQ project folder
project_path = Path(__file__).resolve().parent.parent

# Locate the raw dataset folder
raw_folder = project_path / "dataset" / "raw"

# Find the Excel file
excel_files = list(raw_folder.glob("*.xls"))

if not excel_files:
    raise FileNotFoundError("No .xls file found in dataset/raw")

file_path = excel_files[0]

# Read the Excel dataset
df = pd.read_excel(file_path)

# Display basic information
print("\n========== DATASET OVERVIEW ==========")

print("\nDataset file:", file_path.name)

print("\nNumber of rows and columns:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 records:")
print(df.head())

print("\nColumn data types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nDataset information:")
df.info()
print("\n========== DATA QUALITY CHECK ==========")

print("\nTotal rows:", len(df))

print("Total columns:", len(df.columns))

print("\nMissing values in each column:")
print(df.isnull().sum().to_string())

print("\nTotal missing values:")
print(df.isnull().sum().sum())

print("\nTotal duplicate rows:")
print(df.duplicated().sum())

print("\nUnique Order IDs:")
print(df["Order ID"].nunique())

print("\nUnique Customers:")
print(df["Customer ID"].nunique())

print("\nDate range:")
print("First order:", df["Order Date"].min())
print("Last order:", df["Order Date"].max())