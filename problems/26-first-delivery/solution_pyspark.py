from pyspark.sql import functions as F


def solve(t):
    done = t["attempts"].filter(F.col("status") == "DELIVERED")
    return done.groupBy("parcel_id").agg(F.min("attempted").alias("delivered_on"))
