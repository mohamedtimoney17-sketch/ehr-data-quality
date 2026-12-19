-- Check references against the Patient table before grouping.
WITH review AS (
 SELECT o.*, CASE WHEN p.resource_id IS NULL THEN 'Broken reference'
   WHEN o.status='entered-in-error' THEN 'Voided'
   WHEN o.value IS NULL THEN 'Missing value'
   WHEN o.unit != 'kg' OR o.unit IS NULL THEN 'Unexpected unit'
   ELSE 'Ready' END AS outcome
 FROM source o LEFT JOIN patients p ON o.subject='Patient/'||p.resource_id
)
SELECT site,outcome,count(*) AS records,
 round(100.0*count(*)/sum(count(*)) OVER (PARTITION BY site),2) AS site_pct
FROM review GROUP BY site,outcome ORDER BY site,outcome;
