# Walkthrough - Automated Weekly Reporting Pipeline

I have successfully built and verified the Automated Weekly Reporting Pipeline. This pipeline automates the ingestion, cleaning, and reporting of weekly transaction data.

## 1. Data Generation
I generated 3 weeks of synthetic data with controlled anomalies using `src/generate_data.py`.
- **Anomalies Injected**: Missing categories, inconsistent channel names (e.g., "ONL", "online"), invalid dates, duplicates, and negative amounts.
- **Reproducibility**: Used `np.random.seed(42)` to ensure consistent results.

## 2. Pipeline Execution
The pipeline (`src/pipeline.py`) processed the raw data through the following stages:
1.  **Load**: Ingested 3 CSV files from `raw/`.
2.  **Clean**:
    -   Fixed invalid dates and dropped rows with NaT.
    -   Removed duplicate transaction IDs.
    -   Standardized channels to 'Online', 'Offline', 'POS'.
    -   Filled missing categories with 'Undefined'.
    -   Converted negative amounts to absolute values.
3.  **Transform**: Aggregated data to create weekly summaries and KPIs.
4.  **Export**: Saved cleaned data, reports, and charts.

## 3. Results & Verification
The verification script (`tests/verify.py`) passed all checks:
- [x] Raw and Clean directories exist.
- [x] Clean data has no nulls in critical fields.
- [x] No duplicate transactions.
- [x] Channels are standardized.
- [x] Amounts are positive.
- [x] Reports and Charts are generated.

### Generated Charts

#### Weekly Revenue Trend
![Weekly Revenue Trend](charts/line_weekly_revenue.png)

#### Top Categories
![Top Categories](charts/top_categories.png)

#### Channel Share
![Channel Share](charts/channel_pie.png)

## 4. Key Outputs
-   **Clean Data**: `clean/clean_data_YYYYMMDD.csv`
-   **Summary Report**: `reports/weekly_summary.csv`
-   **KPIs**: `reports/kpis.json`

## 5. How to Run
You can reproduce this entire workflow using the demo script:
```bash
./run_demo.sh
```
Or manually:
```bash
python src/generate_data.py
python src/pipeline.py
```
