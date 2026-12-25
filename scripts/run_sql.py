import duckdb

con = duckdb.connect()
con.execute("CREATE VIEW fact AS SELECT * FROM read_csv_auto('cu/fact_trans.csv')")
con.execute("CREATE VIEW dim_class AS SELECT * FROM read_csv_auto('cu/dim_class.csv')")
con.execute("CREATE VIEW dim_trans AS SELECT * FROM read_csv_auto('cu/dim_trans.csv')")

queries = {
    "Q1_fraud_vs_normal_count": """
        SELECT c.Class, c.prediction, COUNT(*) AS tx_count
        FROM fact f
        JOIN dim_class c ON f.Class = c.Class
        GROUP BY c.Class, c.prediction
        ORDER BY c.Class
    """,
    "Q2_amount_stats_by_class": """
        SELECT c.Class, c.prediction,
               ROUND(SUM(f.Amount), 2) AS total_amount,
               ROUND(AVG(f.Amount), 2) AS avg_amount,
               ROUND(MAX(f.Amount), 2) AS max_amount
        FROM fact f
        JOIN dim_class c ON f.Class = c.Class
        GROUP BY c.Class, c.prediction
        ORDER BY c.Class
    """,
    "Q3_top_10_fraud_amounts": """
        SELECT f.tx_id, f.Time, f.Amount, c.prediction
        FROM fact f
        JOIN dim_class c ON f.Class = c.Class
        WHERE f.Class = 1
        ORDER BY f.Amount DESC
        LIMIT 10
    """,
    "Q4_fraud_by_time_bucket": """
        SELECT CAST(FLOOR(d.Time / 3600) AS INT) AS hour_bucket,
               COUNT(*) AS total_tx,
               SUM(CASE WHEN f.Class = 1 THEN 1 ELSE 0 END) AS fraud_tx,
               ROUND(100.0 * SUM(CASE WHEN f.Class = 1 THEN 1 ELSE 0 END) / COUNT(*), 3) AS fraud_rate_pct
        FROM fact f
        JOIN dim_trans d ON f.tx_id = d.tx_id AND f.Time = d.Time
        GROUP BY hour_bucket
        ORDER BY hour_bucket
        LIMIT 15
    """,
    "Q5_join_integrity_check": """
        SELECT COUNT(*) AS fact_rows,
               COUNT(c.Class) AS matched_class,
               COUNT(d.tx_id) AS matched_trans
        FROM fact f
        LEFT JOIN dim_class c ON f.Class = c.Class
        LEFT JOIN dim_trans d ON f.tx_id = d.tx_id
    """
}

output_lines = []
for name, q in queries.items():
    df = con.execute(q).df()
    block = f"\n=== {name} ===\n{df.to_string(index=False)}"
    print(block)
    output_lines.append(block)

with open("sql_results.txt", "w", encoding="utf-8") as out:
    out.write("\n".join(output_lines))