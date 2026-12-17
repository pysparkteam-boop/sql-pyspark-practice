# 28. Detect Sudden Sensor Changes

Compare each reading to the previous available reading from the same sensor by ascending seq. Each sequence number is unique within its sensor. Report jumps of at least 10 units in either direction with the signed change.

## Inputs

- [samples](data/samples.csv) — sensor (string), seq (int), reading (int)

Return `sensor,seq,delta` in that column order. Row order is ignored. Empty input cells mean NULL.

## Check your reasoning

Sensor A drops from 40 to 30 at sequence 5. The gap in sequence numbers is allowed. Sensor B starts at 100 and has no previous value at that point.

## Try both ways

From the repository root, write a DuckDB query or define `solve(t)` returning a PySpark DataFrame. Access each input by its table name in `t`.

```sh
python run.py 28 --engine sql --file my_answer.sql
python run.py 28 --engine pyspark --file my_answer.py
```

Compare your result with [expected rows](expected.csv), then review [SQL](solution.sql) and [PySpark](solution_pyspark.py). [Continue with related practice on PySpark.in](https://pyspark.in/challenges/?utm_source=github&utm_medium=referral&utm_campaign=practice30&utm_content=sensor-jumps).
