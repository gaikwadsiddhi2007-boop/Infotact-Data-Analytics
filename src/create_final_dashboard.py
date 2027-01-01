
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
output_dir = BASE_DIR / "output"

dashboard = pd.read_csv(output_dir / "dashboard_summary.csv")
anomalies = pd.read_csv(output_dir / "cost_anomalies.csv")

anomaly_summary = (
    anomalies.groupby(
        ["billing_date", "provider_name", "service_category"]
    )
    .agg(
        anomaly_count=("anomaly_status",
                       lambda x: (x == "High Cost Anomaly").sum())
    )
    .reset_index()
)

final_data = dashboard.merge(
    anomaly_summary,
    on=["billing_date", "provider_name", "service_category"],
    how="left"
)

final_data["anomaly_count"] = (
    final_data["anomaly_count"].fillna(0).astype(int)
)

final_data.to_csv(
    output_dir / "final_dashboard_data.csv",
    index=False
)

print("Final dashboard dataset created!")
print("Total rows:", len(final_data))
print("Saved to:", output_dir / "final_dashboard_data.csv")
