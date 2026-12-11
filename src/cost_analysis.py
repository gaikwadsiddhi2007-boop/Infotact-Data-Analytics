import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

database_file = BASE_DIR / "database" / "finopsflow.duckdb"

conn = duckdb.connect(str(database_file))

print("\n1. Total cost by cloud provider")

print(conn.execute("""
    SELECT cloud_provider, ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_billing
    GROUP BY cloud_provider
""").fetchdf())

print("\n2. Cost by service")

print(conn.execute("""
    SELECT cloud_provider, service,
           ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_billing
    GROUP BY cloud_provider, service
    ORDER BY total_cost DESC
""").fetchdf())

print("\n3. Daily cloud spending")

print(conn.execute("""
    SELECT date, ROUND(SUM(cost), 2) AS daily_cost
    FROM cloud_billing
    GROUP BY date
    ORDER BY date
""").fetchdf())

conn.close()