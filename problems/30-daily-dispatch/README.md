# 30. Rebuild Daily Dispatch Snapshots

For each shipment and UTC calendar day with events, select the latest event. At equal timestamps the larger unique event_id wins. Emit the winning event only if its status is READY. Do not carry status into other days.

## Inputs

- [events](data/events.csv) — shipment_id (int), event_id (int), at_utc (timestamp), status (string)

Return `shipment_id,day_key,event_id` in that column order. Row order is ignored. Empty input cells mean NULL.

## Check your reasoning

Shipment 7 ends April 1 cancelled despite an earlier READY. Filtering first would bring that row back. On April 2 it qualifies again. For shipment 8, ID 6 wins the tie even though it appears first in the file.

## Try both ways

From the repository root, write a DuckDB query or define `solve(t)` returning a PySpark DataFrame. Access each input by its table name in `t`.

```sh
python run.py 30 --engine sql --file my_answer.sql
python run.py 30 --engine pyspark --file my_answer.py
```

Compare your result with [expected rows](expected.csv), then review [SQL](solution.sql) and [PySpark](solution_pyspark.py). [Continue with related practice on PySpark.in](https://pyspark.in/challenges/?utm_source=github&utm_medium=referral&utm_campaign=practice30&utm_content=daily-dispatch).
