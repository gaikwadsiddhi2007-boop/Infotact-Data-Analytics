

\# FinOpsFlow – Week 2 Report

\## FOCUS Data Normalization and dbt Transformation



\### 1. Objective

To standardize AWS and Azure billing data using a common FOCUS-style schema and implement SQL-based transformations using dbt and DuckDB.



\### 2. FOCUS Data Normalization

Developed `focus\_normalization.py` using Python and Pandas.



Implemented mappings:

\- UsageStartDate / Date → ChargePeriodStart

\- Service / ServiceName → ServiceName

\- UsageType / MeterCategory → ServiceCategory

\- UnblendedCost / Cost → EffectiveCost



Additional fields:

\- ProviderName

\- SourceCostField



\### 3. Data Integration

Combined AWS and Azure billing records into a unified dataset.



Output:

\- focus\_normalized.csv

\- focus\_normalized.parquet



Total records: 10

AWS records: 5

Azure records: 5



\### 4. dbt Configuration

Installed and configured:

\- dbt Core

\- dbt-duckdb adapter



Connected dbt to the existing FinOpsFlow DuckDB database.



\### 5. SQL Transformation Models



Created two models:



\*\*stg\_cloud\_billing\*\*

\- Standardizes billing fields.

\- Converts billing dates and costs.

\- Filters null and negative costs.



\*\*mart\_cloud\_cost\_summary\*\*

\- Aggregates billing records by date, provider, service and category.

\- Calculates total cost.

\- Calculates average cost.

\- Counts billing records.



\### 6. Data Quality Testing

Implemented dbt tests for:

\- Not-null fields.

\- Accepted cloud provider values.

\- Required cost fields.



Executed dbt tests successfully.



\### 7. Technologies Used

Python, Pandas, DuckDB, dbt Core, dbt-duckdb, SQL, CSV and Parquet.



\### 8. Outcome

Successfully integrated normalized AWS and Azure billing data into DuckDB and implemented tested dbt transformation models for cloud cost analysis.



Note: The current implementation covers a subset of FOCUS-style fields, not the complete FOCUS specification. Account-level aggregation is pending because account identifiers are unavailable in the source datasets.



\### 9. Next Steps

\- Unit economics integration.

\- Dashboard development.

\- Cloud spending anomaly detection.



