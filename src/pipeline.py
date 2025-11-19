import pandas as pd
import numpy as np
import argparse
import logging
import yaml
import os
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns
import json

# Setup logging
logging.basicConfig(
    filename='pipeline.log',
    level=logging.INFO,
    format='%(asctime)s %(levelname)s:%(message)s'
)

def load_config(config_path='config.yaml'):
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def load_data(raw_dir):
    logging.info(f"Loading data from {raw_dir}")
    all_files = [os.path.join(raw_dir, f) for f in os.listdir(raw_dir) if f.endswith('.csv')]
    df_list = []
    for filename in all_files:
        try:
            df = pd.read_csv(filename)
            df_list.append(df)
            logging.info(f"Loaded {filename} with {len(df)} rows")
        except Exception as e:
            logging.error(f"Failed to load {filename}: {e}")
    
    if not df_list:
        raise ValueError("No CSV files found in raw directory")
        
    combined_df = pd.concat(df_list, ignore_index=True)
    logging.info(f"Total rows loaded: {len(combined_df)}")
    return combined_df

def clean_data(df, config):
    logging.info("Starting data cleaning")
    initial_rows = len(df)
    
    # 1. Fix dates
    df['date'] = pd.to_datetime(df['date'], errors='coerce', dayfirst=config['date_format']['dayfirst'])
    nat_count = df['date'].isna().sum()
    if nat_count > 0:
        logging.warning(f"Dropped {nat_count} rows with invalid dates")
        df = df.dropna(subset=['date'])
    
    if df.empty:
        raise ValueError("All dates are invalid, cannot proceed")

    # 2. Remove duplicates
    duplicates = df.duplicated(subset=['transaction_id']).sum()
    if duplicates > 0:
        logging.info(f"Dropping {duplicates} duplicate transaction_ids")
        df = df.drop_duplicates(subset=['transaction_id'])
    
    # 3. Standardize channels
    channel_map = config['channel_mapping']
    df['channel'] = df['channel'].map(channel_map).fillna('Unknown')
    
    # 4. Fill missing categories
    missing_cats = df['category'].isna().sum()
    if missing_cats > 0:
        logging.info(f"Filling {missing_cats} missing categories with '{config['defaults']['missing_category']}'")
        df['category'] = df['category'].fillna(config['defaults']['missing_category'])
    
    # 5. Absolute amounts
    neg_amounts = (df['amount'] < 0).sum()
    if neg_amounts > 0:
        logging.info(f"Converting {neg_amounts} negative amounts to absolute values")
        df['amount'] = df['amount'].abs()
        
    logging.info(f"Cleaning complete. Rows remaining: {len(df)} (Dropped {initial_rows - len(df)})")
    return df

def transform_data(df):
    logging.info("Transforming data")
    
    # Weekly Summary
    df['week_start'] = df['date'].dt.to_period('W').apply(lambda r: r.start_time)
    weekly_summary = df.groupby('week_start').agg(
        total_revenue=('amount', 'sum'),
        total_transactions=('transaction_id', 'count'),
        avg_amount=('amount', 'mean')
    ).reset_index()
    
    # Top Category & Channel per week (simplified for summary)
    # For the requested summary format, we'll calculate global top for simplicity or per week if needed.
    # The requirement says: week_start, total_revenue, total_transactions, avg_amount, top_category, top_channel
    
    top_cats = []
    top_chans = []
    
    for week in weekly_summary['week_start']:
        week_data = df[df['week_start'] == week]
        top_cats.append(week_data['category'].mode()[0] if not week_data.empty else 'N/A')
        top_chans.append(week_data['channel'].mode()[0] if not week_data.empty else 'N/A')
        
    weekly_summary['top_category'] = top_cats
    weekly_summary['top_channel'] = top_chans
    
    # KPIs
    kpis = {
        'total_revenue': float(df['amount'].sum()),
        'total_transactions': int(len(df)),
        'avg_transaction_value': float(df['amount'].mean()),
        'top_category_overall': df['category'].mode()[0]
    }
    
    # Channel Breakdown
    channel_breakdown = df.groupby('channel')['amount'].sum().reset_index()
    
    return weekly_summary, kpis, channel_breakdown

def export_data(df, weekly_summary, kpis, channel_breakdown, config):
    logging.info("Exporting data and reports")
    
    clean_dir = config['paths']['clean_dir']
    reports_dir = config['paths']['reports_dir']
    charts_dir = config['paths']['charts_dir']
    
    os.makedirs(clean_dir, exist_ok=True)
    os.makedirs(reports_dir, exist_ok=True)
    os.makedirs(charts_dir, exist_ok=True)
    
    # Save Clean Data
    timestamp = datetime.now().strftime("%Y%m%d")
    clean_path = os.path.join(clean_dir, f"clean_data_{timestamp}.csv")
    df.to_csv(clean_path, index=False)
    logging.info(f"Saved clean data to {clean_path}")
    
    # Save Reports
    weekly_summary.to_csv(os.path.join(reports_dir, "weekly_summary.csv"), index=False)
    channel_breakdown.to_csv(os.path.join(reports_dir, "channel_breakdown.csv"), index=False)
    
    with open(os.path.join(reports_dir, "kpis.json"), 'w') as f:
        json.dump(kpis, f, indent=4)
        
    # Generate Charts
    # 1. Weekly Revenue Trend
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=weekly_summary, x='week_start', y='total_revenue', marker='o')
    plt.title('Weekly Revenue Trend')
    plt.xlabel('Week Start')
    plt.ylabel('Revenue')
    plt.grid(True)
    plt.savefig(os.path.join(charts_dir, "line_weekly_revenue.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    # 2. Top Categories
    top_cats = df.groupby('category')['amount'].sum().sort_values(ascending=False).head(10).reset_index()
    plt.figure(figsize=(10, 6))
    sns.barplot(data=top_cats, x='amount', y='category')
    plt.title('Top 10 Categories by Revenue')
    plt.xlabel('Revenue')
    plt.ylabel('Category')
    plt.savefig(os.path.join(charts_dir, "top_categories.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    # 3. Channel Share
    plt.figure(figsize=(8, 8))
    plt.pie(channel_breakdown['amount'], labels=channel_breakdown['channel'], autopct='%1.1f%%')
    plt.title('Revenue Share by Channel')
    plt.savefig(os.path.join(charts_dir, "channel_pie.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    logging.info("Export complete")

def main():
    parser = argparse.ArgumentParser(description="Automated Weekly Reporting Pipeline")
    parser.add_argument('--raw_dir', default='raw/', help='Directory containing raw CSV files')
    parser.add_argument('--clean_dir', default='clean/', help='Directory to save clean data')
    parser.add_argument('--reports_dir', default='reports/', help='Directory to save reports')
    parser.add_argument('--charts_dir', default='charts/', help='Directory to save charts')
    args = parser.parse_args()
    
    try:
        config = load_config()
        # Override config paths with CLI args if provided (optional, but good practice to sync)
        config['paths']['raw_dir'] = args.raw_dir
        config['paths']['clean_dir'] = args.clean_dir
        config['paths']['reports_dir'] = args.reports_dir
        config['paths']['charts_dir'] = args.charts_dir
        
        df = load_data(config['paths']['raw_dir'])
        df_clean = clean_data(df, config)
        weekly_summary, kpis, channel_breakdown = transform_data(df_clean)
        export_data(df_clean, weekly_summary, kpis, channel_breakdown, config)
        
        print("Pipeline completed successfully. Check pipeline.log for details.")
        
    except Exception as e:
        logging.critical(f"Pipeline failed: {e}")
        print(f"Pipeline failed: {e}")
        exit(1)

if __name__ == "__main__":
    main()
