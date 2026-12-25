from pathlib import Path
import duckdb
import pandas as pd

con = duckdb.connect()
sql_summary = con.execute("""
    SELECT
        f.Class,
        c.prediction,
        COUNT(*) AS tx_count,
        ROUND(SUM(f.Amount), 2) AS total_amount,
        ROUND(AVG(f.Amount), 2) AS avg_amount
    FROM read_parquet('cu/fact_trans.parquet') f
    LEFT JOIN read_csv_auto('cu/dim_class.csv') c
        ON f.Class = c.Class
    GROUP BY f.Class, c.prediction
    ORDER BY f.Class
""").df()

fact = pd.read_parquet("cu/fact_trans.parquet")
top_fraud = fact[fact["Class"] == 1].sort_values("Amount", ascending=False).head(5)

output_text = (
    "=== DuckDB Parquet Query ===\n"
    + sql_summary.to_string(index=False)
    + "\n\n=== Top 5 Fraud Transactions (Pandas) ===\n"
    + top_fraud[["tx_id", "Time", "Amount"]].to_string(index=False)
    + "\n"
)

print(output_text)

out_path = Path("query_test_results.txt")
out_path.write_text(output_text, encoding="utf-8")
print(f"Saved results to: {out_path.resolve()}")