# Automated Weekly Reporting Pipeline

## Overview
This project implements an automated pipeline to process weekly transaction data. It handles data ingestion, cleaning, transformation, and reporting.

## Quick Start

1.  **Setup Environment**:
    ```bash
    python -m venv venv
    venv\Scripts\activate  # Windows
    pip install -r requirements.txt
    ```

2.  **Run Demo**:
    ```bash
    ./run_demo.sh
    ```
    Or manually:
    ```bash
    python src/generate_data.py
    python src/pipeline.py
    ```

## Features
- **Deterministic Data Generation**: Reproducible datasets with anomalies.
- **Robust Cleaning**: Handles dates, duplicates, channels, and missing values.
- **Automated Reporting**: Generates CSV summaries, JSON KPIs, and PNG charts.
- **Logging**: Detailed execution logs in `pipeline.log`.
- **Configuration**: Customizable via `config.yaml`.

## Project Structure
- `src/`: Source code.
- `raw/`: Generated raw CSVs.
- `clean/`: Processed data.
- `reports/`: Summary reports.
- `charts/`: Visualizations.
- `tests/`: Verification scripts.
