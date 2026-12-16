# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

## Project Overview
FinOpsFlow is a cloud cost intelligence and analytics project designed to analyse AWS and Microsoft Azure billing data. It helps understand cloud spending patterns through data ingestion, validation, database management and cost analysis.

The project aims to support better cloud cost visibility and informed cost-management decisions.

## Internship Details
- **Organization:** Infotact IT Solutions
- **Domain:** Data Analytics
- **Duration:** 3 Months
- **Project:** FinOpsFlow

## Objectives
- Integrate AWS and Azure billing datasets.
- Standardize cloud billing data into a common structure.
- Validate data quality and accuracy.
- Store and analyse billing data using DuckDB.
- Identify provider-wise, service-wise and daily spending patterns.
- Generate reports for cloud cost analysis.

## Technologies Used
- Python
- Pandas
- DuckDB
- SQL
- Parquet
- CSV
- Git and GitHub

## Project Structure
```text
Infotact-Data-Analytics/
│
├── data/
│   ├── aws/
│   └── azure/
│
├── database/
│   ├── finopsflow.duckdb
│   └── setup_database.py
│
├── docs/
│   └── data-validation.md
│
├── output/
│   ├── combined_billing.parquet
│   ├── provider_costs.csv
│   ├── service_costs.csv
│   └── daily_costs.csv
│
├── src/
│   ├── ingest_billing.py
│   ├── cost_analysis.py
│   └── validate_billing.py
│
└── README.md
```

## Current Project Features

1. **Data Ingestion:** Combines AWS and Azure billing datasets.
2. **Data Validation:** Checks required columns, missing values, invalid dates, invalid costs, negative costs and duplicate records.
3. **Database Management:** Stores billing data in DuckDB.
4. **Cost Analysis:** Analyses cloud spending by provider, service and date.
5. **CSV Export:** Generates separate CSV reports for cost analysis.

## Dataset Summary
- AWS billing records: 5
- Azure billing records: 5
- Total records: 10
- Combined cloud cost: 706.25

## How to Run the Project

### 1. Install dependencies
```bash
pip install pandas pyarrow duckdb
```

### 2. Run data ingestion
```bash
python src/ingest_billing.py
```

### 3. Run data validation
```bash
python src/validate_billing.py
```

### 4. Set up the database
```bash
python database/setup_database.py
```

### 5. Run cost analysis
```bash
python src/cost_analysis.py
```

## Project Outputs
- Combined billing data in Parquet format.
- DuckDB database containing cloud billing records.
- Provider-wise cost report.
- Service-wise cost report.
- Daily cloud spending report.

## Future Development
- Cloud cost anomaly detection.
- Unit economics analysis.
- Interactive cost intelligence dashboard.
- Advanced cloud spending insights.

## Author
**Siddhi Gaikwad**

Data Analytics Intern | Infotact IT Solutions