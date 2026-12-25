
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load database credentials from .env
load_dotenv()

# Read database settings
host = os.getenv("MYSQL_HOST")
port = os.getenv("MYSQL_PORT")
user = os.getenv("MYSQL_USER")
password = os.getenv("MYSQL_PASSWORD")
database = os.getenv("MYSQL_DATABASE")

# Create MySQL connection URL
connection_url = (
    f"mysql+pymysql://{user}:{password}"
    f"@{host}:{port}/{database}"
)

# Create database engine
engine = create_engine(connection_url)

# Test the connection
try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT DATABASE()"))
        print("Connected successfully!")
        print("Current database:", result.scalar())

except Exception as error:
    print("Connection failed!")
    print(error)
