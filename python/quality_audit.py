
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOCATE PROJECT AND LOAD DATASET
# ==========================================

project_path = Path(__file__).resolve().parent.parent
raw_folder = project_path / "dataset" / "raw"

excel_files = list(raw_folder.glob("*.xls"))

if not excel_files:
    print("ERROR: No Excel .xls file found inside dataset/raw")
    raise SystemExit

file_path = excel_files[0]

print("Dataset:", file_path.name)

df = pd.read_excel(file_path)

print("\n========== ADVANCED DATA QUALITY AUDIT ==========")

# ==========================================
# 2. ROW ID CHECK
# ==========================================

print("\n1. ROW ID CHECK")

print("Total rows:", len(df))
print("Unique Row IDs:", df["Row ID"].nunique())
print("Duplicate Row IDs:", df["Row ID"].duplicated().sum())

# ==========================================
# 3. DATE CHECK
# ==========================================

print("\n2. DATE CHECK")

today = pd.Timestamp.today().normalize()

print(
    "Ship date before order date:",
    (df["Ship Date"] < df["Order Date"]).sum()
)

future_orders = df[df["Order Date"] > today]

print("Future order dates:", len(future_orders))

print("\nFUTURE-DATED RECORDS:")

if len(future_orders) > 0:
    print(
        future_orders[
            [
                "Order ID",
                "Order Date",
                "Ship Date",
                "Customer Name",
                "Product Name",
                "Sales",
                "Profit"
            ]
        ].to_string(index=False)
    )

    print("\nFuture date range:")
    print("Earliest:", future_orders["Order Date"].min())
    print("Latest:", future_orders["Order Date"].max())
else:
    print("No future-dated records found.")

# ==========================================
# 4. NUMERIC CHECK
# ==========================================

print("\n3. NUMERIC CHECK")

print("Sales less than or equal to zero:",
      (df["Sales"] <= 0).sum())

print("Quantity less than or equal to zero:",
      (df["Quantity"] <= 0).sum())

print("Discount below zero:",
      (df["Discount"] < 0).sum())

print("Discount above one:",
      (df["Discount"] > 1).sum())

# ==========================================
# 5. BUSINESS CATEGORY CHECK
# ==========================================

print("\n4. BUSINESS CATEGORY CHECK")

columns_to_check = [
    "Category",
    "Sub-Category",
    "Segment",
    "Region",
    "Ship Mode"
]

for column in columns_to_check:
    print(f"\n{column}:")
    print(df[column].value_counts().to_string())

# ==========================================
# 6. ORDER ANALYSIS
# ==========================================

print("\n5. ORDER ANALYSIS")

order_sizes = df.groupby("Order ID").size()

print("Unique orders:", df["Order ID"].nunique())
print("Average rows per order:", round(order_sizes.mean(), 2))
print("Maximum rows in one order:", order_sizes.max())
print("Minimum rows in one order:", order_sizes.min())

# ==========================================
# 7. FINANCIAL SUMMARY
# ==========================================

print("\n6. FINANCIAL SUMMARY")

print(
    df[
        ["Sales", "Profit", "Discount", "Quantity"]
    ].describe()
)

# ==========================================
# 8. NEGATIVE PROFIT ANALYSIS
# ==========================================

print("\n7. NEGATIVE PROFIT ANALYSIS")

negative_profit = df[df["Profit"] < 0]

print("Records with negative profit:", len(negative_profit))
print("Total loss from negative-profit records:",
      round(negative_profit["Profit"].sum(), 2))

# ==========================================
# 9. FINAL RESULT
# ==========================================

print("\n========== AUDIT COMPLETED ==========")
