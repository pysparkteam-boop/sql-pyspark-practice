from pyspark.sql import functions as F
from pyspark.sql.window import Window


def solve(t):
    w = Window.partitionBy("sensor").orderBy("seq")
    delta = F.col("reading") - F.lag("reading").over(w)
    changes = t["samples"].select("sensor", "seq", delta.alias("delta"))
    return changes.filter(F.abs("delta") >= 10)
