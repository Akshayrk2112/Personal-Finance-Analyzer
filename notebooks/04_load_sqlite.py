
import pandas as pd
import sqlite3
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# File paths
csv_path = (
    BASE_DIR / "data" / "processed" /
    "personal_finance_cleaned.csv"
)

database_path = (
    BASE_DIR / "data" / "processed" /
    "personal_finance.db"
)

schema_path = BASE_DIR / "sql" / "schema.sql"

# Load cleaned CSV
df = pd.read_csv(csv_path)

print("Cleaned CSV loaded:", len(df), "records")

# Connect to SQLite database
connection = sqlite3.connect(database_path)

# Create database table
with open(schema_path, "r", encoding="utf-8") as file:
    schema = file.read()

connection.executescript(schema)

# Clear old records so the script can be safely rerun
connection.execute("DELETE FROM transactions")

# Insert records
df.to_sql(
    "transactions",
    connection,
    if_exists="append",
    index=False
)

connection.commit()

# Verify database
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM transactions")
record_count = cursor.fetchone()[0]

print("\nDatabase created successfully!")
print("Records inserted:", record_count)

# Display first five records
cursor.execute("""
    SELECT transaction_id, date, category, amount
    FROM transactions
    LIMIT 5
""")

print("\nFIRST FIVE DATABASE RECORDS")

for row in cursor.fetchall():
    print(row)

connection.close()
