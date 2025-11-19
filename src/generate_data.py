import pandas as pd
import numpy as np
import os
import random
from datetime import datetime, timedelta

def generate_data():
    np.random.seed(42)
    random.seed(42)
    
    os.makedirs("raw", exist_ok=True)
    
    categories = ['Electronics', 'Fashion', 'Home', 'Beauty', 'Sports', np.nan]
    channels = ['Online', 'online', 'ONL', 'Offline', 'POS', 'Unknown']
    cities = ['New York', 'London', 'Paris', 'Tokyo', 'Berlin']
    
    # Generate 3 weeks of data
    start_date = datetime(2023, 1, 1)
    
    for week_num in range(1, 4):
        n_rows = 100
        
        data = {
            'transaction_id': [f'TXN_{week_num}_{i}' for i in range(n_rows)],
            'date': [],
            'category': np.random.choice(categories, n_rows, p=[0.18, 0.18, 0.18, 0.18, 0.18, 0.1]),
            'amount': np.random.uniform(-100, 1000, n_rows).round(2), # Includes negative amounts
            'channel': np.random.choice(channels, n_rows),
            'city': np.random.choice(cities, n_rows)
        }
        
        # Generate dates with some malformed ones
        for i in range(n_rows):
            dt = start_date + timedelta(days=random.randint(0, 6))
            if random.random() < 0.05:
                data['date'].append("invalid_date")
            elif random.random() < 0.05:
                data['date'].append(dt.strftime("%d-%m-%Y")) # Different format
            else:
                data['date'].append(dt.strftime("%Y-%m-%d"))
        
        df = pd.DataFrame(data)
        
        # Introduce duplicates
        if week_num == 1:
            df = pd.concat([df, df.iloc[:5]]) # 5 duplicates
            
        filename = f"raw/week{week_num}.csv"
        df.to_csv(filename, index=False)
        print(f"Generated {filename} with {len(df)} rows")
        
        start_date += timedelta(days=7)

if __name__ == "__main__":
    generate_data()
