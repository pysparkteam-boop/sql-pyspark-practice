# 26. Find the First Successful Delivery

Report the earliest DELIVERED date per parcel. Ignore retries and omit parcels with no successful delivery.

## Inputs

- [attempts](data/attempts.csv) — parcel_id (int), attempted (date), status (string)

Return `parcel_id,delivered_on` in that column order. Row order is ignored. Empty input cells mean NULL.

## Check your reasoning

Parcel 11 failed on March 1. Taking its minimum date before checking status gives the wrong day. Parcel 12 must disappear entirely.

## Try both ways

From the repository root, write a DuckDB query or define `solve(t)` returning a PySpark DataFrame. Access each input by its table name in `t`.

```sh
python run.py 26 --engine sql --file my_answer.sql
python run.py 26 --engine pyspark --file my_answer.py
```

Compare your result with [expected rows](expected.csv), then review [SQL](solution.sql) and [PySpark](solution_pyspark.py). [Continue with related practice on PySpark.in](https://pyspark.in/challenges/first-order-date-per-customer/?utm_source=github&utm_medium=referral&utm_campaign=practice30&utm_content=first-delivery).
