import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from practice import core


@pytest.mark.parametrize("number,wrong_query", [
    ("24", "SELECT employee_id, CASE WHEN salary > 55000 THEN 'A' ELSE 'B' END FROM payroll"),
    ("25", "SELECT strftime(login_day, '%Y-%m'), count(*) FROM logins GROUP BY 1"),
    ("26", "SELECT parcel_id, min(attempted) FROM attempts GROUP BY parcel_id"),
    ("27", "SELECT store_id, sum(cents) FROM ledger GROUP BY store_id"),
    ("28", "WITH c AS (SELECT sensor, seq, reading-lag(reading) OVER (PARTITION BY sensor ORDER BY seq) AS d FROM samples) SELECT * FROM c WHERE d >= 10"),
    ("29", "SELECT line_id, sku FROM items WHERE sku NOT IN (SELECT sku FROM catalog)"),
    ("30", "SELECT shipment_id, CAST(at_utc AS DATE), event_id FROM events WHERE status = 'READY'"),
])
def test_reject_common_mistake(number, wrong_query):
    folder = core.resolve(number)
    _, rows = core.run_sql(folder, wrong_query)
    ok, _ = core.compare(folder, rows)
    assert not ok
