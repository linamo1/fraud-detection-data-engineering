# Credit Card Fraud Detection – Data Engineering Pipeline (KNIME & Python)

## 1. Project Overview
This project implements an end-to-end **Data Engineering Pipeline** built with **KNIME Analytics Platform** and **Python** (migrating the architecture from AWS Glue). It processes financial transaction data through a three-layer architecture (**Raw → Clean → Curated**), enforces data quality rules, models the data into a Star Schema (`Fact` & `Dimension` tables), executes analytical SQL queries, and benchmarks storage formats (**CSV vs. Parquet**).

---

## 2. Repository Structure
```text
├── workflows/
│   ├── Data Engineering Project.knwf.zip   # Stage 1: Raw -> Clean workflow
│   └── stage3.knwf                         # Stage 2/3: Curated & Final pipeline
├── scripts/
│   ├── run_sql.py                          # Executes analytical SQL queries
│   ├── query_test.py                       # Tests SQL queries against curated tables
│   ├── compare.py                          # Compares CSV vs. Parquet outputs
│   └── bench_parquet.py                    # Benchmarks Parquet read/write performance
├── results/
│   ├── sql_results.txt                     # Output of the 5 analytical SQL queries
│   └── parquet_comparison.txt              # CSV vs. Parquet benchmark results
└── screenshots/                            # Result verification screenshots
```

> **Note on Data:** Large local datasets (`fact_trans.csv`, `fact_trans.parquet`, `dim_trans.csv`, `dim_class.csv`) are intentionally excluded from GitHub to keep the repository lightweight.

---

## 3. Data Architecture
- **Raw Layer:** Original unmodified source transaction data.
- **Clean Layer:** Deduplicated, imputed, validated, and transformed data processed via KNIME (`Duplicate Row Filter`, `Missing Value`, `Rule-based Row Splitter`, `Math Formula`).
- **Curated Layer:** Star Schema analytical model consisting of:
  - `fact_trans` (283,726 rows)
  - `dim_trans`
  - `dim_class`

---

## 4. Analytical SQL Insights (`results/sql_results.txt`)
1. **Q1 – Fraud vs. Normal Count:** `283,253` legitimate transactions vs. `473` fraudulent transactions.
2. **Q2 – Amount Statistics by Class:**
   - **Legitimate:** Total = `25,043,410.29` | Avg = `88.41` | Max = `25,691.16`
   - **Fraud:** Total = `58,591.39` | Avg = `123.87` | Max = `2,125.87`
3. **Q3 – Top 10 Fraud Amounts:** Ranging from `2,125.87` (`Row175384`) down to `996.27` (`Row232390`).
4. **Q4 – Fraud by Time Bucket (`hour_bucket`):** Highest fraud rate occurred at hour `2` (`1.335%`, 21 fraud out of 1,573 tx); highest fraud count occurred at hour `11` (`43` fraud transactions).
5. **Q5 – Join Integrity Check:** All `283,726` rows in `fact_trans` matched cleanly with both `dim_class` and `dim_trans` (100% referential integrity).

---

## 5. Storage Benchmark: CSV vs. Parquet (`results/parquet_comparison.txt`)
| Metric | CSV | Parquet | Improvement |
| :--- | :--- | :--- | :--- |
| **File Size** | 7.05 MB | 3.09 MB | **56.1% smaller** |
| **Avg Read Time** | 0.2538 s | 0.0682 s | **3.72× faster** |

---

## 6. How to Run (Reproducibility)
1. Clone this repository:
   ```bash
   git clone https://github.com/linamo1/fraud-detection-data-engineering.git
   ```
2. Open **KNIME Analytics Platform**, import and run:
   - `workflows/Data Engineering Project.knwf.zip`
   - `workflows/stage3.knwf`
3. Run the Python analysis & benchmark scripts:
   ```bash
   python scripts/run_sql.py
   python scripts/bench_parquet.py
   python scripts/compare.py
   ```
   Outputs are saved in the `results/` directory.

---

## 7. Team & Security
- **Repository & Documentation:** Lina Fadda (`linamo1`) ,NOHA,HUDA
- **Security Note:** No passwords, API keys, or sensitive credentials are stored in this repository.
