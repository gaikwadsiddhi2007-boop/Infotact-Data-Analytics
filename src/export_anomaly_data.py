
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

db_path = BASE_DIR / "database" / "finopsflow.duckdb"
output_dir = BASE_DIR / "output"
output_dir.mkdir(exist_ok=True)

con = duckdb.connect(str(db_path), read_only=True)

query = """
SELECT *
FROM mart_cost_anomalies
ORDER BY effective_cost DESC
"""

anomaly_data = con.execute(query).df()

output_file = output_dir / "cost_anomalies.csv"
anomaly_data.to_csv(output_file, index=False)

print("Anomaly export completed!")
print("Total records:", len(anomaly_data))
print("High-cost anomalies:", 
      (anomaly_data["anomaly_status"] == "High Cost Anomaly").sum())
print("Saved to:", output_file)

con.close()
