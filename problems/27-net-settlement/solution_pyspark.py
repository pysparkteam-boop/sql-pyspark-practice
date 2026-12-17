from pyspark.sql import functions as F


def solve(t):
    amount = F.col("cents")
    signed = F.when(F.col("kind") == "REFUND", -amount).otherwise(amount)
    return t["ledger"].groupBy("store_id").agg(F.sum(signed).alias("net_cents"))
