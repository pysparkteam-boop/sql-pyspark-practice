WITH ranked AS (
    SELECT *, CAST(at_utc AS DATE) AS day_key,
           row_number() OVER (
               PARTITION BY shipment_id, CAST(at_utc AS DATE)
               ORDER BY at_utc DESC, event_id DESC
           ) AS rn
    FROM events
)
SELECT shipment_id, day_key, event_id FROM ranked
WHERE rn = 1 AND status = 'READY';
