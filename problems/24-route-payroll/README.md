# 24. Reconcile Two Payroll Exports

Route every employee exactly once. Salary above 55000 goes to A, salary at or below 55000 goes to B, and missing pay goes to REVIEW.

## Inputs

- [payroll](data/payroll.csv) — employee_id (int), salary (int)

Return `employee_id,file_code` in that column order. Row order is ignored. Empty input cells mean NULL.

## Check your reasoning

Employee 2 earns exactly 55000 and belongs in B. Employee 4 belongs in neither numeric filter. Check that every original ID appears once, even when two employees earn the same amount.

## Try both ways

From the repository root, write a DuckDB query or define `solve(t)` returning a PySpark DataFrame. Access each input by its table name in `t`.

```sh
python run.py 24 --engine sql --file my_answer.sql
python run.py 24 --engine pyspark --file my_answer.py
```

Compare your result with [expected rows](expected.csv), then review [SQL](solution.sql) and [PySpark](solution_pyspark.py). [Continue with related practice on PySpark.in](https://pyspark.in/challenges/filter-rows-with-a-condition/?utm_source=github&utm_medium=referral&utm_campaign=practice30&utm_content=route-payroll).
