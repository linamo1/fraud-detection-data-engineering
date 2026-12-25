import os, time, pandas as pd

csv_path = "cu/fact_trans.csv"
pq_path = "cu/fact_trans.parquet"

df = pd.read_csv(csv_path)
df.to_parquet(pq_path, index=False, compression="snappy")

def avg_time(fn, runs=3):
    t = []
    for _ in range(runs):
        s = time.perf_counter()
        fn()
        t.append(time.perf_counter() - s)
    return sum(t) / len(t)

csv_mb = os.path.getsize(csv_path) / (1024 * 1024)
pq_mb = os.path.getsize(pq_path) / (1024 * 1024)

print(f"CSV     -> {csv_mb:.2f} MB | read: {avg_time(lambda: pd.read_csv(csv_path)):.4f}s")
print(f"Parquet -> {pq_mb:.2f} MB | read: {avg_time(lambda: pd.read_parquet(pq_path)):.4f}s")