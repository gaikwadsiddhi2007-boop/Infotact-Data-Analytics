import duckdb
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database and output paths
database_file = BASE_DIR / "database" / "finopsflow.duckdb"
output_dir = BASE_DIR / "output"

# Connect to database
conn = duckdb.connect(str(database_file))

print("\nFINOPSFLOW - COST EFFICIENCY ANALYSIS")
print("=" * 45)

# 1. Highest-cost cloud services

print("\n1. Highest-cost cloud services")

service_analysis = conn.execute("""
    SELECT
        cloud_provider,
        service,
        ROUND(SUM(cost), 2) AS total_cost,
        ROUND(
            SUM(cost) * 100.0 /
            (SELECT SUM(cost) FROM cloud_billing),
            2
        ) AS cost_percentage
    FROM cloud_billing
    GROUP BY cloud_provider, service
    ORDER BY total_cost DESC
""").fetchdf()

print(service_analysis)

# 2. Classify service spending

print("\n2. Service spending classification")

spending_classification = conn.execute("""
    WITH service_totals AS (
        SELECT
            cloud_provider,
            service,
            SUM(cost) AS total_cost
        FROM cloud_billing
        GROUP BY cloud_provider, service
    )
    SELECT
        cloud_provider,
        service,
        ROUND(total_cost, 2) AS total_cost,
        CASE
            WHEN total_cost > (SELECT AVG(total_cost)
                               FROM service_totals)
            THEN 'High Spending'
            ELSE 'Normal Spending'
        END AS spending_status
    FROM service_totals
    ORDER BY total_cost DESC
""").fetchdf()

print(spending_classification)

# 3. AWS vs Azure service cost comparison

print("\n3. AWS vs Azure service cost comparison")

provider_comparison = conn.execute("""
    SELECT
        service,
        ROUND(SUM(CASE
            WHEN cloud_provider = 'AWS' THEN cost
            ELSE 0
        END), 2) AS aws_cost,

        ROUND(SUM(CASE
            WHEN cloud_provider = 'Azure' THEN cost
            ELSE 0
        END), 2) AS azure_cost

    FROM cloud_billing
    GROUP BY service
    ORDER BY service
""").fetchdf()

print(provider_comparison)

# 4. Export cost efficiency reports

service_analysis.to_csv(
    output_dir / "service_cost_efficiency.csv",
    index=False
)

spending_classification.to_csv(
    output_dir / "spending_classification.csv",
    index=False
)

provider_comparison.to_csv(
    output_dir / "provider_comparison.csv",
    index=False
)

conn.close()

print("\nAll cost efficiency reports exported successfully!")