# Implementation Plan - Automated Weekly Reporting Pipeline

# Goal Description
Build a production-ready Automated Weekly Reporting Pipeline in Python. The pipeline will ingest raw transaction data, clean and transform it, and generate comprehensive reports and visualizations. It will feature deterministic data generation, robust logging, CLI configuration, and automated verification.

## User Review Required
> [!IMPORTANT]
> - **Data Versioning**: Cleaned data will be saved with a timestamp (e.g., `clean_data_YYYYMMDD.csv`) to ensure safety.
> - **Channel Mapping**: Explicit mapping: `{'online': 'Online', 'ONL': 'Online', 'offline': 'Offline', 'POS': 'POS'}`.
> - **Negative Amounts**: Will be converted to absolute values.

## Proposed Changes

### Project Structure
- `src/`: Source code (`generate_data.py`, `pipeline.py`).
- `tests/`: Verification scripts (`verify.py`).
- `raw/`, `clean/`, `reports/`, `charts/`: Data directories.
- `config.yaml`: Configuration file.
- `requirements.txt`: Dependencies.
- `.github/workflows/test.yml`: CI configuration.

### Configuration & Setup
- [NEW] `requirements.txt`: `pandas>=1.4`, `numpy`, `matplotlib`, `seaborn`, `python-dateutil`, `pytest`.
- [NEW] `config.yaml`: Stores paths, channel mappings, date formats, and outlier thresholds.
- [NEW] `.github/workflows/test.yml`: Runs `pytest` on push.

### Data Generation (`src/generate_data.py`)
- [NEW] `src/generate_data.py`:
    - Uses `np.random.seed(42)` for reproducibility.
    - Generates `week1.csv`, `week2.csv`, `week3.csv`.
    - Injects specific anomalies: missing categories, inconsistent channels, wrong dates, duplicates, negative amounts.

### Pipeline Logic (`src/pipeline.py`)
- [NEW] `src/pipeline.py`:
    - **CLI**: Uses `argparse` to accept directory paths.
    - **Logging**: Logs to `pipeline.log` (INFO/DEBUG).
    - **Load**: Reads all CSVs from `raw_dir`.
    - **Clean**:
        - Dates: `pd.to_datetime(..., errors='coerce', dayfirst=False)`. Log NaT counts.
        - Duplicates: Drop by `transaction_id`. Log dropped count.
        - Channels: Map using config.
        - Amounts: `abs()`.
        - Missing Categories: Fill with "Undefined".
    - **Transform**:
        - `weekly_summary`: `week_start`, `total_revenue`, `total_transactions`, `avg_amount`, `top_category`, `top_channel`.
        - `kpis`: JSON dictionary.
        - `channel_breakdown`: CSV report.
    - **Export**:
        - Saves `clean/clean_data_YYYYMMDD.csv`.
        - Saves reports to `reports/`.
        - Saves charts to `charts/` (Line, Bar, Pie) with `dpi=150`.

### Verification & Demo
- [NEW] `tests/verify.py`:
    - Checks file existence.
    - Validates data quality (nulls, duplicates, schema).
    - Checks chart generation.
- [NEW] `run_demo.sh`: Runs generation, pipeline, and displays summary.
- [NEW] `README.md` & `demo.md`: Documentation and pitch.

## Verification Plan

### Automated Tests
- Run `pytest` (which will run `tests/verify.py` or equivalent).
- CI check via GitHub Actions.

### Manual Verification
- Execute `run_demo.sh` and observe output.
- Inspect `pipeline.log` for correct logging details.
- Open generated charts to verify aesthetics.
