import gdown
import os

def download_datasets():
    """Download the datasets from Google Drive"""
    
    # Create data directory
    os.makedirs('data', exist_ok=True)
    
    # Download Historical Trader Data
    historical_data_url = "https://drive.google.com/uc?id=1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs"
    historical_data_path = "data/historical_trader_data.csv"
    
    print("Downloading Historical Trader Data...")
    gdown.download(historical_data_url, historical_data_path, quiet=False)
    
    # Download Fear Greed Index Data
    fear_greed_url = "https://drive.google.com/uc?id=1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf"
    fear_greed_path = "data/fear_greed_index.csv"
    
    print("Downloading Fear Greed Index Data...")
    gdown.download(fear_greed_url, fear_greed_path, quiet=False)
    
    print("Datasets downloaded successfully!")

if __name__ == "__main__":
    download_datasets() 