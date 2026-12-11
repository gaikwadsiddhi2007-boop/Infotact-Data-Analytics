
import pandas as pd
from pathlib import Path

# Find the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate AWS and Azure datasets
aws_file = BASE_DIR / "data" / "aws" / "aws_billing.csv"
azure_file = BASE_DIR / "data" / "azure" / "azure_billing.csv"

# Create output folder
output_dir = BASE_DIR / "output"
output_dir.mkdir(exist_ok=True)

# Read AWS data
aws = pd.read_csv(aws_file)

aws = aws.rename(columns={
    "UsageStartDate": "date",
    "Service": "service",
    "UsageType": "category",
    "UnblendedCost": "cost"
})

aws["cloud_provider"] = "AWS"

# Read Azure data
azure = pd.read_csv(azure_file)

azure = azure.rename(columns={
    "Date": "date",
    "ServiceName": "service",
    "MeterCategory": "category",
    "Cost": "cost"
})

azure["cloud_provider"] = "Azure"

# Combine both datasets
billing = pd.concat([aws, azure], ignore_index=True)

# Convert data types
billing["date"] = pd.to_datetime(billing["date"])
billing["cost"] = pd.to_numeric(billing["cost"])

# Save combined data
output_file = output_dir / "combined_billing.parquet"
billing.to_parquet(output_file, index=False)

# Display results
print("\nCombined Cloud Billing Data:")
print(billing)

print("\nTotal records:", len(billing))
print("Total cloud cost:", billing["cost"].sum())

print("\nParquet file created successfully!")
