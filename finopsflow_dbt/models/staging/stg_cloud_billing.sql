
{{ config(materialized='view') }}

SELECT
    CAST(ChargePeriodStart AS DATE) AS billing_date,
    ProviderName AS provider_name,
    ServiceName AS service_name,
    ServiceCategory AS service_category,
    CAST(EffectiveCost AS DOUBLE) AS effective_cost,
    SourceCostField AS source_cost_field

FROM focus_billing

WHERE EffectiveCost IS NOT NULL
  AND EffectiveCost >= 0
