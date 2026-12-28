
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

aws_file = BASE_DIR / "data" / "aws" / "aws_billing.csv"
azure_file = BASE_DIR / "data" / "azure" / "azure_billing.csv"

output_dir = BASE_DIR / "output"
output_dir.mkdir(exist_ok=True)

# Read AWS billing data
aws = pd.read_csv(aws_file)

aws_normalized = pd.DataFrame({
    "ChargePeriodStart": pd.to_datetime(
        aws["UsageStartDate"], errors="coerce"
    ),
    "ServiceName": aws["Service"],
    "ServiceCategory": aws["UsageType"],
    "EffectiveCost": pd.to_numeric(
        aws["UnblendedCost"], errors="coerce"
    ),
    "ProviderName": "AWS",
    "SourceCostField": "UnblendedCost"
})

# Read Azure billing data
azure = pd.read_csv(azure_file)

azure_normalized = pd.DataFrame({
    "ChargePeriodStart": pd.to_datetime(
        azure["Date"], errors="coerce"
    ),
    "ServiceName": azure["ServiceName"],
    "ServiceCategory": azure["MeterCategory"],
    "EffectiveCost": pd.to_numeric(
        azure["Cost"], errors="coerce"
    ),
    "ProviderName": "Azure",
    "SourceCostField": "Cost"
})

# Combine normalized billing records
focus_data = pd.concat(
    [aws_normalized, azure_normalized],
    ignore_index=True
)

# Export normalized data
focus_data.to_csv(
    output_dir / "focus_normalized.csv",
    index=False
)

focus_data.to_parquet(
    output_dir / "focus_normalized.parquet",
    index=False
)

print("FOCUS normalization completed!")
print("Total records:", len(focus_data))
print("\nNormalized columns:")
print(focus_data.columns.tolist())
print("\nProvider summary:")
print(focus_data.groupby("ProviderName")["EffectiveCost"].sum())
