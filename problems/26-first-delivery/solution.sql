SELECT parcel_id, min(attempted) AS delivered_on
FROM attempts
WHERE status = 'DELIVERED'
GROUP BY parcel_id;
