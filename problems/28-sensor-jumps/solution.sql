WITH changes AS (
    SELECT sensor, seq, reading - lag(reading) OVER (PARTITION BY sensor ORDER BY seq) AS delta
    FROM samples
)
SELECT sensor, seq, delta FROM changes WHERE abs(delta) >= 10;
