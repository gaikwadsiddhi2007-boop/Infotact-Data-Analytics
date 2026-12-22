# FinOpsFlow – Data Quality Validation & OLAP Benchmark

## 1. Overview

The data validation module checks the quality and consistency of combined AWS and Azure billing data before further analysis.

The project also includes an OLAP performance benchmark using DuckDB to evaluate analytical queries on a large dataset.

## 2. Data Validation Checks

1. **Required Columns:** Checks whether essential billing columns are available.
2. **Missing Values:** Identifies empty values in important fields.
3. **Invalid Dates:** Detects dates that cannot be converted into valid date values.
4. **Negative Costs:** Identifies billing records with negative cost values.
5. **Duplicate Records:** Detects duplicate billing entries.

## 3. Dataset Summary

The validation module displays:

- Total number of billing records.
- Total cloud expenditure.

## 4. OLAP Performance Benchmark

A separate benchmark module was developed to test DuckDB analytical performance using 1 million synthetic billing records.

### Benchmark Configuration

- Database: DuckDB
- Dataset size: 1,000,000 records
- Storage format: Parquet
- Compression: ZSTD

### Performance Results

| Operation | Execution time |
|---|---:|
| Category-wise aggregation | 0.0404 seconds |
| Direct Parquet query | 0.0652 seconds |

### Benchmark Features

- Generates 1 million synthetic billing records.
- Exports data into compressed Parquet format.
- Performs provider-wise cost aggregation.
- Performs category-wise cost aggregation.
- Tests direct analytical queries on Parquet files.
- Measures query execution time.

**Note:** Benchmark records are synthetic and used only for performance testing. They are separate from the original AWS and Azure billing datasets.

## 5. Technologies Used

- Python
- Pandas
- DuckDB
- Parquet
- PyArrow

## 6. Execution

Run the validation module:

`python src/validate_billing.py`

Run the OLAP benchmark:

`python src/benchmark_olap.py`

## 7. Purpose

These modules help improve the reliability of cloud billing data and demonstrate analytical query performance using DuckDB and Parquet.