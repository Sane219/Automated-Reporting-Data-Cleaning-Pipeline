import os
import pandas as pd
import json
import sys

def verify_outputs():
    print("Verifying outputs...")
    
    # 1. Check directories exist
    assert os.path.exists('raw'), "Raw directory missing"
    assert os.path.exists('clean'), "Clean directory missing"
    assert os.path.exists('reports'), "Reports directory missing"
    assert os.path.exists('charts'), "Charts directory missing"
    
    # 2. Check Clean Data
    clean_files = [f for f in os.listdir('clean') if f.startswith('clean_data_')]
    assert len(clean_files) > 0, "No clean data file found"
    clean_file = os.path.join('clean', clean_files[0])
    
    df = pd.read_csv(clean_file)
    
    # Check for nulls in critical columns
    assert df['transaction_id'].isnull().sum() == 0, "Null transaction_ids found"
    assert df['date'].isnull().sum() == 0, "Null dates found"
    
    # Check for duplicates
    assert df['transaction_id'].duplicated().sum() == 0, "Duplicate transaction_ids found"
    
    # Check channel standardization
    valid_channels = {'Online', 'Offline', 'POS', 'Unknown'}
    unique_channels = set(df['channel'].unique())
    assert unique_channels.issubset(valid_channels), f"Invalid channels found: {unique_channels - valid_channels}"
    
    # Check absolute amounts
    assert (df['amount'] < 0).sum() == 0, "Negative amounts found"
    
    # 3. Check Reports
    assert os.path.exists('reports/weekly_summary.csv'), "Weekly summary missing"
    summary = pd.read_csv('reports/weekly_summary.csv')
    assert summary['total_revenue'].sum() > 0, "Total revenue is 0 or negative"
    
    assert os.path.exists('reports/kpis.json'), "KPIs JSON missing"
    with open('reports/kpis.json') as f:
        kpis = json.load(f)
    assert kpis['total_revenue'] > 0, "KPI total revenue is 0"
    
    # 4. Check Charts
    charts = ['line_weekly_revenue.png', 'top_categories.png', 'channel_pie.png']
    for chart in charts:
        path = os.path.join('charts', chart)
        assert os.path.exists(path), f"Chart {chart} missing"
        assert os.path.getsize(path) > 1024, f"Chart {chart} is too small (likely empty)"
        
    print("Verification PASSED!")

if __name__ == "__main__":
    try:
        verify_outputs()
    except AssertionError as e:
        print(f"Verification FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Verification ERROR: {e}")
        sys.exit(1)
