from pyspark.sql import functions as F


def solve(t):
    route = (F.when(F.col("salary").isNull(), "REVIEW")
             .when(F.col("salary") > 55000, "A").otherwise("B"))
    return t["payroll"].select("employee_id", route.alias("file_code"))
