import os
import time
from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent
csv_path = base_dir / "cu" / "fact_trans.csv"
pq_path = base_dir / "cu" / "fact_trans.parquet"
out_path = base_dir / "parquet_comparison.txt"

if not pq_path.exists():
    df_tmp = pd.read_csv(csv_path)
    df_tmp.to_parquet(pq_path, index=False, compression="snappy")

def avg_read_time(fn, runs=3):
    times = []
    for _ in range(runs):
        t0 = time.perf_counter()
        fn()
        times.append(time.perf_counter() - t0)
    return sum(times) / len(times)

csv_mb = os.path.getsize(csv_path) / (1024 * 1024)
pq_mb = os.path.getsize(pq_path) / (1024 * 1024)

csv_sec = avg_read_time(lambda: pd.read_csv(csv_path))
pq_sec = avg_read_time(lambda: pd.read_parquet(pq_path))

size_saving_pct = ((csv_mb - pq_mb) / csv_mb * 100) if csv_mb else 0.0
speedup_x = (csv_sec / pq_sec) if pq_sec else 0.0

report = (
    "CSV vs Parquet Comparison (fact_trans)\n"
    "--------------------------------------\n"
    f"CSV size      : {csv_mb:.2f} MB\n"
    f"Parquet size  : {pq_mb:.2f} MB\n"
    f"Size saving   : {size_saving_pct:.1f}%\n\n"
    f"CSV avg read  : {csv_sec:.4f} s\n"
    f"Parquet avg   : {pq_sec:.4f} s\n"
    f"Speedup       : {speedup_x:.2f}x\n"
)

out_path.write_text(report, encoding="utf-8")
print(report)
print(f"Saved to: {out_path}")