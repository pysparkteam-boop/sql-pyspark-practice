from pyspark.sql import functions as F


def solve(t):
    return t["items"].join(t["catalog"], "sku", "left_anti").select("line_id", "sku")
