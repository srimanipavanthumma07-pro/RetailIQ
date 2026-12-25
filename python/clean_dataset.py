
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

project_path = Path(__file__).resolve().parent.parent

raw_folder = project_path / "dataset" / "raw"
cleaned_folder = project_path / "dataset" / "cleaned"

# Create cleaned folder automatically
cleaned_folder.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. FIND AND LOAD ORIGINAL DATASET
# ==========================================

excel_files = list(raw_folder.glob("*.xls"))

if not excel_files:
    print("ERROR: Original Excel file not found.")
    raise SystemExit

file_path = excel_files[0]

print("Loading dataset:", file_path.name)

df = pd.read_excel(file_path)

original_rows = len(df)

print("Original records:", original_rows)

# ==========================================
# 3. REMOVE EXTRA SPACES FROM TEXT
# ==========================================

text_columns = df.select_dtypes(
    include=["object", "str"]
).columns

for column in text_columns:
    df[column] = df[column].apply(
        lambda value: value.strip()
        if isinstance(value, str)
        else value
    )

# ==========================================
# 4. REMOVE DUPLICATE ROW IDs
# ==========================================

duplicate_count = df["Row ID"].duplicated().sum()

df = df.drop_duplicates(
    subset=["Row ID"],
    keep="first"
)

print("Duplicate Row IDs removed:", duplicate_count)

# ==========================================
# 5. HANDLE DATE COLUMNS
# ==========================================

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    errors="coerce"
)

invalid_date_count = (
    df["Order Date"].isna() |
    df["Ship Date"].isna()
).sum()

if invalid_date_count > 0:
    print("ERROR: Invalid dates found:", invalid_date_count)
    raise SystemExit(
        "Please investigate invalid dates before continuing."
    )

# Fixed reference date for a reproducible project audit
AS_OF_DATE = pd.Timestamp("2026-12-23")

# Flag future orders instead of deleting them
df["Is Future Order"] = (
    df["Order Date"] > AS_OF_DATE
)

# ==========================================
# 6. VALIDATE NUMERIC COLUMNS
# ==========================================

numeric_columns = [
    "Sales",
    "Profit",
    "Discount",
    "Quantity"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

if df[numeric_columns].isna().any().any():
    print("ERROR: Missing or invalid numeric values found.")
    raise SystemExit(
        "Please investigate numeric data before continuing."
    )

# Do not remove negative profits.
# Negative profit represents a business loss.

# ==========================================
# 7. VALIDATE BUSINESS RULES
# ==========================================

invalid_sales = (df["Sales"] <= 0).sum()
invalid_quantity = (df["Quantity"] <= 0).sum()

invalid_discount = (
    (df["Discount"] < 0) |
    (df["Discount"] > 1)
).sum()

invalid_shipping = (
    df["Ship Date"] < df["Order Date"]
).sum()

if (
    invalid_sales > 0
    or invalid_quantity > 0
    or invalid_discount > 0
    or invalid_shipping > 0
):
    print("ERROR: Business rule violations detected.")
    print("Invalid sales:", invalid_sales)
    print("Invalid quantity:", invalid_quantity)
    print("Invalid discount:", invalid_discount)
    print("Invalid shipping dates:", invalid_shipping)

    raise SystemExit(
        "Please investigate these records before continuing."
    )

# ==========================================
# 8. ADD USEFUL DATE INFORMATION
# ==========================================

df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month
df["Order Month Name"] = df["Order Date"].dt.month_name()
df["Order Quarter"] = (
    "Q" + df["Order Date"].dt.quarter.astype(str)
)

# ==========================================
# 9. SAVE CLEANED DATASET
# ==========================================

output_file = (
    cleaned_folder / "superstore_cleaned.csv"
)

df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

# ==========================================
# 10. FINAL CLEANING REPORT
# ==========================================

print("\n========== DATA CLEANING REPORT ==========")

print("Original records:", original_rows)
print("Final records:", len(df))
print("Records removed:", original_rows - len(df))

print(
    "Future-dated records flagged:",
    df["Is Future Order"].sum()
)

print(
    "Negative-profit records retained:",
    (df["Profit"] < 0).sum()
)

print(
    "Total sales:",
    round(df["Sales"].sum(), 2)
)

print(
    "Total profit:",
    round(df["Profit"].sum(), 2)
)

print(
    "Unique orders:",
    df["Order ID"].nunique()
)

print(
    "Unique customers:",
    df["Customer ID"].nunique()
)

print("\nCleaned dataset saved successfully!")
print("Location:", output_file)

print("\n========== CLEANING COMPLETED ==========")
