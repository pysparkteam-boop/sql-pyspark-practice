from pyspark.sql import functions as F


def solve(t):
    month = F.date_format("login_day", "yyyy-MM").alias("month_key")
    return t["logins"].groupBy(month).agg(F.countDistinct("reader").alias("readers"))
