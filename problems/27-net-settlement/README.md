# 27. Reconcile Store Refunds

Compute net cash in cents for every store in the ledger. Amounts are positive. Add SALE entries and subtract REFUND entries. Keep negative and zero totals.

## Inputs

- [ledger](data/ledger.csv) — entry_id (int), store_id (int), kind (string), cents (int)

Return `store_id,net_cents` in that column order. Row order is ignored. Empty input cells mean NULL.

## Check your reasoning

Store 2 issued a refund for a sale from an earlier period. Store 3 breaks even. Store 1 has two genuine sales for the same amount, so summing distinct amounts loses revenue.

## Try both ways

From the repository root, write a DuckDB query or define `solve(t)` returning a PySpark DataFrame. Access each input by its table name in `t`.

```sh
python run.py 27 --engine sql --file my_answer.sql
python run.py 27 --engine pyspark --file my_answer.py
```

Compare your result with [expected rows](expected.csv), then review [SQL](solution.sql) and [PySpark](solution_pyspark.py). [Continue with related practice on PySpark.in](https://pyspark.in/challenges/total-sales-amount-by-each-customer/?utm_source=github&utm_medium=referral&utm_campaign=practice30&utm_content=net-settlement).
