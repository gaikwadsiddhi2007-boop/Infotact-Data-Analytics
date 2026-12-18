import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

database_file = BASE_DIR / "database" / "finopsflow.duckdb"
output_dir = BASE_DIR / "output"

conn = duckdb.connect(str(database_file))

print("\nFINOPSFLOW - UNIT ECONOMICS ANALYSIS")
print("=" * 45)

# 1. Average cost per billing record
print("\n1. Average cost per billing record")

average_cost = conn.execute("""
    SELECT ROUND(AVG(cost), 2)
    FROM cloud_billing
""").fetchone()[0]

print("Average cost:", average_cost)

# 2. Cost by cloud provider
# 2. Provider-wise cost contribution

print("\n2. Provider-wise cost contribution")

provider_analysis = conn.execute("""
    SELECT
        cloud_provider,
        ROUND(SUM(cost), 2) AS total_cost,
        ROUND(AVG(cost), 2) AS average_cost,
        COUNT(*) AS total_records,
        ROUND(
            SUM(cost) * 100.0 /
            (SELECT SUM(cost) FROM cloud_billing),
            2
        ) AS cost_percentage
    FROM cloud_billing
    GROUP BY cloud_provider
    ORDER BY total_cost DESC
""").fetchdf()

print(provider_analysis)

provider_analysis.to_csv(
    output_dir / "unit_economics.csv",
    index=False
)

# 3. Cost by category

print("\n3. Category-wise cost analysis")

category_analysis = conn.execute("""
    SELECT
        category,
        ROUND(SUM(cost), 2) AS total_cost,
        ROUND(
            SUM(cost) * 100.0 /
            (SELECT SUM(cost) FROM cloud_billing),
            2
        ) AS cost_percentage
    FROM cloud_billing
    GROUP BY category
    ORDER BY total_cost DESC
""").fetchdf()

print(category_analysis)

category_analysis.to_csv(
    output_dir / "category_cost_analysis.csv",
    index=False
)