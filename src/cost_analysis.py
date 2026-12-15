import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

database_file = BASE_DIR / "database" / "finopsflow.duckdb"

conn = duckdb.connect(str(database_file))

print("\n1. Total cost by cloud provider")

provider_costs = conn.execute("""
    SELECT cloud_provider, ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_billing
    GROUP BY cloud_provider
""").fetchdf()

print(provider_costs)

provider_costs.to_csv(
    BASE_DIR / "output" / "provider_costs.csv",
    index=False
)

print("Provider-wise costs exported successfully!")

print("\n2. Cost by service")

service_costs = conn.execute("""
    SELECT cloud_provider, service,
           ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_billing
    GROUP BY cloud_provider, service
    ORDER BY total_cost DESC
""").fetchdf()

print(service_costs)

service_costs.to_csv(
    BASE_DIR / "output" / "service_costs.csv",
    index=False
)

print("Service-wise costs exported successfully!")

print("\n3. Daily cloud spending")

daily_costs = conn.execute("""
    SELECT date, ROUND(SUM(cost), 2) AS daily_cost
    FROM cloud_billing
    GROUP BY date
    ORDER BY date
""").fetchdf()

print(daily_costs)

daily_costs.to_csv(
    BASE_DIR / "output" / "daily_costs.csv",
    index=False
)

print("Daily spending exported successfully!")