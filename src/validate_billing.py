
import pandas as pd
from pathlib import Path

# Locate project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Read combined billing data
file_path = BASE_DIR / "output" / "combined_billing.parquet"
billing = pd.read_parquet(file_path)

print("\nFINOPSFLOW - DATA QUALITY REPORT")
print("=" * 40)

# 1. Check required columns
required_columns = [
    "date", "service", "category",
    "cost", "cloud_provider"
]

missing_columns = [
    col for col in required_columns
    if col not in billing.columns
]

print("\n1. Required column check:")
print("PASS" if not missing_columns else f"FAIL: {missing_columns}")

# 2. Check missing values
print("\n2. Missing values:")
print(billing[required_columns].isnull().sum())

# 3. Check invalid dates
print("\n3. Invalid dates:")
print(pd.to_datetime(
    billing["date"], errors="coerce"
).isnull().sum())

# 4. Check negative costs
print("\n4. Negative cost records:")
print((billing["cost"] < 0).sum())

# 5. Check duplicate records
print("\n5. Duplicate records:")
print(billing.duplicated().sum())

# 6. Dataset summary
print("\n6. Dataset summary:")
print("Total records:", len(billing))
print("Total cost:", round(billing["cost"].sum(), 2))

print("\nData quality validation completed!")
