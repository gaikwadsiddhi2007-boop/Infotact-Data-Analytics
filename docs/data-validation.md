FinOpsFlow – Data Quality Validation

Overview

The data validation module checks the quality and consistency of combined AWS and Azure billing data.

Validation Checks

1. Required Columns: Checks whether essential billing columns are available.
2. Missing Values: Identifies empty values in important fields.
3. Invalid Dates: Detects dates that cannot be converted into valid date values.
4. Negative Costs: Identifies billing records with negative cost values.
5. Duplicate Records: Detects duplicate billing entries.

Dataset Summary

The module displays:

- Total number of billing records.
- Total cloud expenditure.

Technologies Used

- Python
- Pandas
- Parquet

Execution

Run the validation module using:

"python src/validate_billing.py"

Purpose

This module helps improve the reliability of cloud billing data before further analysis.
