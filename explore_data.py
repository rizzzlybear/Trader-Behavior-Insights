import pandas as pd
import numpy as np

def explore_datasets():
    """Explore the structure of the downloaded datasets"""
    
    print("=== EXPLORING DATASET STRUCTURE ===")
    
    # Load Historical Trader Data
    historical_data = pd.read_csv('data/historical_trader_data.csv')
    print("\n=== HISTORICAL TRADER DATA ===")
    print(f"Shape: {historical_data.shape}")
    print(f"Columns: {list(historical_data.columns)}")
    print("\nFirst 5 rows:")
    print(historical_data.head())
    print("\nData types:")
    print(historical_data.dtypes)
    print("\nMissing values:")
    print(historical_data.isnull().sum())
    
    # Load Fear Greed Index Data
    fear_greed_data = pd.read_csv('data/fear_greed_index.csv')
    print("\n=== FEAR GREED INDEX DATA ===")
    print(f"Shape: {fear_greed_data.shape}")
    print(f"Columns: {list(fear_greed_data.columns)}")
    print("\nFirst 5 rows:")
    print(fear_greed_data.head())
    print("\nData types:")
    print(fear_greed_data.dtypes)
    print("\nMissing values:")
    print(fear_greed_data.isnull().sum())
    
    # Check unique values in key columns
    print("\n=== UNIQUE VALUES ANALYSIS ===")
    
    # For historical data
    if 'Account' in historical_data.columns:
        print(f"Number of unique accounts: {historical_data['Account'].nunique()}")
        print(f"Sample accounts: {historical_data['Account'].unique()[:5]}")
    
    if 'Coin' in historical_data.columns:
        print(f"Number of unique coins: {historical_data['Coin'].nunique()}")
        print(f"Unique coins: {historical_data['Coin'].unique()}")
    
    # For fear greed data
    if 'classification' in fear_greed_data.columns:
        print(f"Unique classifications: {fear_greed_data['classification'].unique()}")
        print(f"Classification counts:\n{fear_greed_data['classification'].value_counts()}")
    
    if 'date' in fear_greed_data.columns:
        print(f"Date range: {fear_greed_data['date'].min()} to {fear_greed_data['date'].max()}")

if __name__ == "__main__":
    explore_datasets() 