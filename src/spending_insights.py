import duckdb
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database and output paths
database_file = BASE_DIR / "database" / "finopsflow.duckdb"
output_dir = BASE_DIR / "output"

# Connect to database
conn = duckdb.connect(str(database_file))

print("\nFINOPSFLOW - CLOUD SPENDING INSIGHTS")
print("=" * 45)

# 1. Highest-spending cloud provider

print("\n1. Highest-spending cloud provider")

top_provider = conn.execute("""
    SELECT
        cloud_provider,
        ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_billing
    GROUP BY cloud_provider
    ORDER BY total_cost DESC
    LIMIT 1
""").fetchdf()

print(top_provider)

# 2. Most expensive cloud service

print("\n2. Most expensive cloud service")

top_service = conn.execute("""
    SELECT
        cloud_provider,
        service,
        ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_billing
    GROUP BY cloud_provider, service
    ORDER BY total_cost DESC
    LIMIT 1
""").fetchdf()

print(top_service)

# 3. Highest-spending category

print("\n3. Highest-spending category")

top_category = conn.execute("""
    SELECT
        category,
        ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_billing
    GROUP BY category
    ORDER BY total_cost DESC
    LIMIT 1
""").fetchdf()

print(top_category)

# 4. Daily cloud spending trends

print("\n4. Daily cloud spending trends")

daily_trends = conn.execute("""
    SELECT
        date,
        ROUND(SUM(cost), 2) AS daily_cost
    FROM cloud_billing
    GROUP BY date
    ORDER BY date
""").fetchdf()

print(daily_trends)

# 5. Generate spending insights

print("\n5. Automated spending insights")

total_spending = conn.execute("""
    SELECT ROUND(SUM(cost), 2)
    FROM cloud_billing
""").fetchone()[0]

average_daily_spending = conn.execute("""
    SELECT ROUND(AVG(daily_cost), 2)
    FROM (
        SELECT SUM(cost) AS daily_cost
        FROM cloud_billing
        GROUP BY date
    )
""").fetchone()[0]

insights = [
    f"Total cloud spending: {total_spending}",
    f"Highest spending provider: {top_provider.iloc[0]['cloud_provider']}",
    f"Most expensive service: {top_service.iloc[0]['service']}",
    f"Highest spending category: {top_category.iloc[0]['category']}",
    f"Average daily spending: {average_daily_spending}"
]

for insight in insights:
    print("-", insight)

with open(output_dir / "spending_insights.txt", "w") as file:
    file.write("FINOPSFLOW - CLOUD SPENDING INSIGHTS\n")
    file.write("\n".join(insights))

print("\nInsights report generated successfully!")

# 6. Export daily spending report

daily_trends.to_csv(
    output_dir / "daily_spending_trends.csv",
    index=False
)

conn.close()

print("\nDaily spending report exported successfully!")
print("Spending insights analysis completed!")