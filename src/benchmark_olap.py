import duckdb
import time
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Benchmark output folder
benchmark_dir = BASE_DIR / "output" / "benchmark"
benchmark_dir.mkdir(parents=True, exist_ok=True)

# Connect to a separate DuckDB database
database_file = benchmark_dir / "benchmark.duckdb"
conn = duckdb.connect(str(database_file))

print("\nFINOPSFLOW - OLAP PERFORMANCE BENCHMARK")
print("=" * 50)

# 1. Generate 1 million benchmark records

print("\nGenerating 1 million billing records...")

start_time = time.time()

conn.execute("""
    CREATE OR REPLACE TABLE benchmark_billing AS
    SELECT
        DATE '2026-01-01' + CAST(i % 365 AS INTEGER) AS date,
        CASE
            WHEN i % 2 = 0 THEN 'Amazon EC2'
            ELSE 'Azure Virtual Machines'
        END AS service,
        CASE
            WHEN i % 3 = 0 THEN 'Compute'
            WHEN i % 3 = 1 THEN 'Storage'
            ELSE 'Database'
        END AS category,
        ROUND(10 + (i % 1000) * 0.25, 2) AS cost,
        CASE
            WHEN i % 2 = 0 THEN 'AWS'
            ELSE 'Azure'
        END AS cloud_provider
    FROM range(1000000) AS t(i)
""")

generation_time = time.time() - start_time

print("Records generated:", conn.execute(
    "SELECT COUNT(*) FROM benchmark_billing"
).fetchone()[0])

print("Generation time:", round(generation_time, 3), "seconds")

# 2. Export benchmark data to Parquet

print("\nExporting benchmark data to Parquet...")

start_time = time.time()

parquet_file = benchmark_dir / "benchmark_billing.parquet"

conn.execute(f"""
    COPY benchmark_billing
    TO '{parquet_file.as_posix()}'
    (FORMAT PARQUET, COMPRESSION ZSTD)
""")

parquet_time = time.time() - start_time

print("Parquet file created successfully!")
print("Export time:", round(parquet_time, 3), "seconds")
print("File size:", round(parquet_file.stat().st_size / (1024 * 1024), 2), "MB")

# 3. OLAP performance testing

print("\nRunning OLAP aggregation queries...")

start_time = time.time()

provider_analysis = conn.execute("""
    SELECT
        cloud_provider,
        ROUND(SUM(cost), 2) AS total_cost,
        COUNT(*) AS total_records
    FROM benchmark_billing
    GROUP BY cloud_provider
""").fetchdf()

query_time = time.time() - start_time

print("\nProvider-wise aggregation:")
print(provider_analysis)

print("\nQuery execution time:", round(query_time, 4), "seconds")


# 4. Category-wise aggregation

start_time = time.time()

category_analysis = conn.execute("""
    SELECT
        category,
        ROUND(SUM(cost), 2) AS total_cost,
        COUNT(*) AS total_records
    FROM benchmark_billing
    GROUP BY category
    ORDER BY total_cost DESC
""").fetchdf()

category_time = time.time() - start_time

print("\nCategory-wise aggregation:")
print(category_analysis)

print("\nCategory query time:", round(category_time, 4), "seconds")

# 5. Save benchmark reports

provider_analysis.to_csv(
    benchmark_dir / "provider_benchmark.csv",
    index=False
)

category_analysis.to_csv(
    benchmark_dir / "category_benchmark.csv",
    index=False
)

print("\nBenchmark reports saved successfully!")

# 6. Query Parquet directly

print("\nTesting direct Parquet OLAP query...")

start_time = time.time()

parquet_analysis = conn.execute(f"""
    SELECT
        cloud_provider,
        ROUND(SUM(cost), 2) AS total_cost,
        COUNT(*) AS total_records
    FROM read_parquet('{parquet_file.as_posix()}')
    GROUP BY cloud_provider
""").fetchdf()

parquet_query_time = time.time() - start_time

print("\nDirect Parquet query results:")
print(parquet_analysis)

print(
    "\nDirect Parquet query time:",
    round(parquet_query_time, 4),
    "seconds"
)

conn.close()

print("\nOLAP PERFORMANCE BENCHMARK COMPLETED!")