# 25. Count Active Readers Across New Year

For each observed calendar month (YYYY-MM), count distinct readers who logged in at least once. Omit months without logins.

## Inputs

- [logins](data/logins.csv) — reader (string), login_day (date)

Return `month_key,readers` in that column order. Row order is ignored. Empty input cells mean NULL.

## Check your reasoning

December 2025 and January 2026 each have two readers. Reader A counts once in each. January 2025 stands alone even though its month number also equals 1.

## Try both ways

From the repository root, write a DuckDB query or define `solve(t)` returning a PySpark DataFrame. Access each input by its table name in `t`.

```sh
python run.py 25 --engine sql --file my_answer.sql
python run.py 25 --engine pyspark --file my_answer.py
```

Compare your result with [expected rows](expected.csv), then review [SQL](solution.sql) and [PySpark](solution_pyspark.py). [Continue with related practice on PySpark.in](https://pyspark.in/challenges/monthly-active-users-count/?utm_source=github&utm_medium=referral&utm_campaign=practice30&utm_content=active-months).
