
{{ config(materialized='table') }}

SELECT
    billing_date,
    provider_name,
    service_name,
    service_category,

    SUM(effective_cost) AS total_cost,
    COUNT(*) AS billing_record_count,
    AVG(effective_cost) AS average_cost

FROM {{ ref('stg_cloud_billing') }}

GROUP BY
    billing_date,
    provider_name,
    service_name,
    service_category
