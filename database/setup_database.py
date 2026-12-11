import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

parquet_file = BASE_DIR / "output" / "combined_billing.parquet"
database_file = BASE_DIR / "database" / "finopsflow.duckdb"

conn = duckdb.connect(str(database_file))

conn.execute("""
    CREATE OR REPLACE TABLE cloud_billing AS
    SELECT *
    FROM read_parquet(?)
""", [str(parquet_file)])

print("DuckDB database created successfully!")

result = conn.execute("""
    SELECT cloud_provider, SUM(cost) AS total_cost
    FROM cloud_billing
    GROUP BY cloud_provider
""").fetchdf()

print(result)
count = conn.execute("""
    SELECT COUNT(*) FROM cloud_billing
""").fetchone()[0]

print("\nTotal records in DuckDB:", count)

conn.close()