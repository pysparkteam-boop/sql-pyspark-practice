SELECT store_id, sum(CASE WHEN kind = 'REFUND' THEN -cents ELSE cents END) AS net_cents
FROM ledger
GROUP BY store_id;
