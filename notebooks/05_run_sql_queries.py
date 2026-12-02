
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

database_path = (
    BASE_DIR / "data" / "processed" /
    "personal_finance.db"
)

sql_path = BASE_DIR / "sql" / "analysis_queries.sql"

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

with open(sql_path, "r", encoding="utf-8") as file:
    sql_content = file.read()

# Split the SQL file into individual statements
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

for number, query in enumerate(queries, start=1):
    print(f"\n{'=' * 50}")
    print(f"SQL QUERY {number}")
    print("=" * 50)

    cursor.execute(query)

    if cursor.description:
        columns = [column[0] for column in cursor.description]

        print(" | ".join(columns))
        print("-" * 50)

        for row in cursor.fetchall():
            print(" | ".join(str(value) for value in row))

connection.close()

print("\nAll SQL queries executed successfully!")
