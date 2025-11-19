# Demo Script

## Elevator Pitch (30s)
"This pipeline automates the tedious task of weekly reporting. It takes raw, messy transaction logs—full of duplicates, bad dates, and inconsistent naming—and turns them into clean, decision-ready datasets and visual dashboards in seconds. It's built to be robust, configurable, and fully automated."

## Key Insights
1.  **Top Category**: The pipeline automatically identifies the highest revenue category each week.
2.  **Channel Split**: Visualizes the revenue distribution across Online, Offline, and POS channels.
3.  **Data Quality**: Automatically fixes thousands of data points (dates, duplicates) that would otherwise break reports.

## How to Reproduce
Run the following command to see the magic happen:
```bash
./run_demo.sh
```

## Visuals
Check the `charts/` folder for:
- `line_weekly_revenue.png`: Revenue trends.
- `top_categories.png`: Best performing categories.
- `channel_pie.png`: Channel distribution.
