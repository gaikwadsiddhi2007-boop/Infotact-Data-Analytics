
{{ config(materialized='table') }}

WITH cost_statistics AS (

    SELECT
        AVG(effective_cost) AS average_cost,
        STDDEV_POP(effective_cost) AS standard_deviation

    FROM {{ ref('stg_cloud_billing') }}

),

anomaly_detection AS (

    SELECT
        billing_date,
        provider_name,
        service_name,
        service_category,
        effective_cost,
        average_cost,
        standard_deviation,

        CASE
            WHEN effective_cost >
                 average_cost + (2 * standard_deviation)
            THEN 'High Cost Anomaly'
            ELSE 'Normal'
        END AS anomaly_status

    FROM {{ ref('stg_cloud_billing') }}
    CROSS JOIN cost_statistics

)

SELECT *
FROM anomaly_detection
