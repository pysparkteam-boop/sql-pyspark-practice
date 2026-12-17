from pyspark.sql import functions as F
from pyspark.sql.window import Window


def solve(t):
    events = t["events"].withColumn("day_key", F.to_date("at_utc"))
    w = Window.partitionBy("shipment_id", "day_key").orderBy(
        F.desc("at_utc"), F.desc("event_id"))
    ranked = events.withColumn("rn", F.row_number().over(w))
    return ranked.filter("rn = 1 AND status = 'READY'").select(
        "shipment_id", "day_key", "event_id")
