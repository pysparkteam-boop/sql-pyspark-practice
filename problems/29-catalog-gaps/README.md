# 29. Quarantine Unknown Product Codes

Return each order line whose SKU has no matching non-null catalog code. A blank code on an order line always needs review. Preserve separate lines for repeated unknown codes.

## Inputs

- [items](data/items.csv) — line_id (int), sku (string)
- [catalog](data/catalog.csv) — product_id (int), sku (string)

Return `line_id,sku` in that column order. Row order is ignored. Empty input cells mean NULL.

## Check your reasoning

Two lines reference X. Both need review. The catalog includes an incomplete record, so NOT IN can evaluate to unknown even for X.

## Try both ways

From the repository root, write a DuckDB query or define `solve(t)` returning a PySpark DataFrame. Access each input by its table name in `t`.

```sh
python run.py 29 --engine sql --file my_answer.sql
python run.py 29 --engine pyspark --file my_answer.py
```

Compare your result with [expected rows](expected.csv), then review [SQL](solution.sql) and [PySpark](solution_pyspark.py). [Continue with related practice on PySpark.in](https://pyspark.in/challenges/customers-who-never-placed-an-order/?utm_source=github&utm_medium=referral&utm_campaign=practice30&utm_content=catalog-gaps).
