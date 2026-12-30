
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

db_path = BASE_DIR / "database" / "finopsflow.duckdb"
output_dir = BASE_DIR / "output"
output_dir.mkdir(exist_ok=True)

con = duckdb.connect(str(db_path), read_only=True)

query = """
SELECT *
FROM mart_dashboard_summary
ORDER BY billing_date, provider_name, service_category
"""

dashboard_data = con.execute(query).df()

output_file = output_dir / "dashboard_summary.csv"
dashboard_data.to_csv(output_file, index=False)

print("Dashboard export completed!")
print("Total rows:", len(dashboard_data))
print("Saved to:", output_file)

con.close()
