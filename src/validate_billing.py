
import pandas as pd
from pathlib import Path

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate billing dataset
file_path = BASE_DIR / "output" / "combined_billing.parquet"

print("\nFINOPSFLOW - DATA QUALITY VALIDATION")
print("=" * 45)

try:
    # Check whether file exists
    if not file_path.exists():
        raise FileNotFoundError("Billing Parquet file not found!")

    # Load billing data
    billing = pd.read_parquet(file_path)

    print("\nFile loaded successfully!")

    # Check required columns
    required_columns = [
        "date", "service", "category",
        "cost", "cloud_provider"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in billing.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    print("\n1. Required columns: PASS")

    # Check missing values
    missing_values = billing[required_columns].isnull().sum()

    print("\n2. Missing values:")
    print(missing_values)

    # Check and convert dates
    billing["date"] = pd.to_datetime(
        billing["date"], errors="coerce"
    )

    invalid_dates = billing["date"].isnull().sum()

    print("\n3. Invalid dates:", invalid_dates)

    # Check numeric costs
    billing["cost"] = pd.to_numeric(
        billing["cost"], errors="coerce"
    )

    invalid_costs = billing["cost"].isnull().sum()

    print("\n4. Invalid cost values:", invalid_costs)

    # Check negative costs
    negative_costs = (billing["cost"] < 0).sum()

    print("\n5. Negative costs:", negative_costs)

    # Check duplicate records
    duplicates = billing.duplicated().sum()

    print("\n6. Duplicate records:", duplicates)

    # Final summary
    print("\nDATASET SUMMARY")
    print("-" * 30)
    print("Total records:", len(billing))
    print("Total cost:", round(billing["cost"].sum(), 2))

    print("\nValidation process completed!")

except FileNotFoundError as error:
    print("\nERROR:", error)

except ValueError as error:
    print("\nVALIDATION ERROR:", error)

except Exception as error:
    print("\nUNEXPECTED ERROR:", error)
