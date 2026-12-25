
import pandas as pd
import os

from pathlib import Path
from dotenv import load_dotenv

from sqlalchemy import (
    create_engine,
    URL,
    text,
    BigInteger,
    String,
    Text,
    Integer,
    Numeric,
    Date,
    Boolean
)

# ==========================================
# 1. PROJECT PATHS
# ==========================================

project_path = Path(__file__).resolve().parent.parent

csv_file = (
    project_path
    / "dataset"
    / "cleaned"
    / "superstore_cleaned.csv"
)

env_file = project_path / ".env"

if not csv_file.exists():
    print("ERROR: Cleaned CSV file not found.")
    raise SystemExit

# ==========================================
# 2. LOAD DATABASE CONFIGURATION
# ==========================================

load_dotenv(env_file)

host = os.getenv("MYSQL_HOST")
port = os.getenv("MYSQL_PORT")
username = os.getenv("MYSQL_USER")
password = os.getenv("MYSQL_PASSWORD")
database = os.getenv("MYSQL_DATABASE")

if not all([host, port, username, password, database]):
    print("ERROR: Check your .env database settings.")
    raise SystemExit

# ==========================================
# 3. CONNECT TO MYSQL
# ==========================================

try:

    connection_url = URL.create(
        drivername="mysql+pymysql",
        username=username,
        password=password,
        host=host,
        port=int(port),
        database=database
    )

    engine = create_engine(connection_url)

    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT DATABASE()")
        )

        print("Connected to database:", result.scalar())

except Exception as error:
    print("MYSQL CONNECTION ERROR:")
    print(error)
    raise SystemExit

# ==========================================
# 4. READ CLEANED DATASET
# ==========================================

print("\nLoading cleaned dataset...")

df = pd.read_csv(
    csv_file,
    parse_dates=["Order Date", "Ship Date"],
    dtype={"Postal Code": "string"}
)

print("Records loaded:", len(df))

# ==========================================
# 5. RENAME COLUMNS
# ==========================================

df.columns = [
    column.strip()
    .lower()
    .replace(" ", "_")
    .replace("/", "_")
    for column in df.columns
]

print("\nColumn names converted to SQL format.")

# ==========================================
# 6. DEFINE MYSQL COLUMN TYPES
# ==========================================

column_types = {

    "row_id": BigInteger(),

    "order_id": String(30),
    "order_date": Date(),
    "ship_date": Date(),
    "ship_mode": String(50),

    "customer_id": String(30),
    "customer_name": String(150),
    "segment": String(50),

    "country_region": String(100),
    "city": String(100),
    "state_province": String(100),
    "postal_code": String(20),
    "region": String(50),

    "product_id": String(50),
    "category": String(50),
    "sub_category": String(100),
    "product_name": Text(),

    "sales": Numeric(14, 4),
    "quantity": Integer(),
    "discount": Numeric(8, 4),
    "profit": Numeric(14, 4),

    "is_future_order": Boolean(),

    "order_year": Integer(),
    "order_month": Integer(),
    "order_month_name": String(20),
    "order_quarter": String(2)
}

# ==========================================
# 7. LOAD DATA INTO MYSQL
# ==========================================

print("\nUploading data to MySQL...")

try:

    df.to_sql(
        name="retail_sales",
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000,
        dtype=column_types
    )

    print("Data uploaded successfully!")

except Exception as error:

    print("DATA UPLOAD ERROR:")
    print(error)
    engine.dispose()
    raise SystemExit

# ==========================================
# 8. VERIFY MYSQL TABLE
# ==========================================

print("\nVerifying uploaded data...")

try:

    with engine.connect() as connection:

        total_records = connection.execute(
            text("SELECT COUNT(*) FROM retail_sales")
        ).scalar_one()

        total_orders = connection.execute(
            text(
                "SELECT COUNT(DISTINCT order_id) "
                "FROM retail_sales"
            )
        ).scalar_one()

        total_customers = connection.execute(
            text(
                "SELECT COUNT(DISTINCT customer_id) "
                "FROM retail_sales"
            )
        ).scalar_one()

        total_sales = connection.execute(
            text("SELECT SUM(sales) FROM retail_sales")
        ).scalar_one()

        total_profit = connection.execute(
            text("SELECT SUM(profit) FROM retail_sales")
        ).scalar_one()

    print("\n========== MYSQL VERIFICATION ==========")

    print("Total records:", total_records)
    print("Unique orders:", total_orders)
    print("Unique customers:", total_customers)
    print("Total sales:", total_sales)
    print("Total profit:", total_profit)

    print("\nMYSQL DATA LOADING COMPLETED!")

except Exception as error:

    print("VERIFICATION ERROR:")
    print(error)

finally:
    engine.dispose()
