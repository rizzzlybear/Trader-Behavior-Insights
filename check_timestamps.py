import pandas as pd

# Load the data
historical_data = pd.read_csv('data/historical_trader_data.csv')
fear_greed_data = pd.read_csv('data/fear_greed_index.csv')

print("=== TIMESTAMP ANALYSIS ===")
print(f"Historical data timestamp sample: {historical_data['Timestamp'].head()}")
print(f"Fear greed timestamp sample: {fear_greed_data['timestamp'].head()}")

# Check the range of values
print(f"\nHistorical timestamp range: {historical_data['Timestamp'].min()} to {historical_data['Timestamp'].max()}")
print(f"Fear greed timestamp range: {fear_greed_data['timestamp'].min()} to {fear_greed_data['timestamp'].max()}")

# Try different conversion methods
print("\n=== CONVERSION TESTS ===")

# Test with milliseconds
try:
    test_ms = pd.to_datetime(historical_data['Timestamp'].iloc[0], unit='ms')
    print(f"Milliseconds conversion: {test_ms}")
except:
    print("Milliseconds conversion failed")

# Test with microseconds
try:
    test_us = pd.to_datetime(historical_data['Timestamp'].iloc[0], unit='us')
    print(f"Microseconds conversion: {test_us}")
except:
    print("Microseconds conversion failed")

# Test with nanoseconds
try:
    test_ns = pd.to_datetime(historical_data['Timestamp'].iloc[0], unit='ns')
    print(f"Nanoseconds conversion: {test_ns}")
except:
    print("Nanoseconds conversion failed")

# Test with seconds (from 1970)
try:
    test_s = pd.to_datetime(historical_data['Timestamp'].iloc[0], unit='s')
    print(f"Seconds conversion: {test_s}")
except:
    print("Seconds conversion failed")

# Test with seconds (from 2000)
try:
    test_s_2000 = pd.to_datetime(historical_data['Timestamp'].iloc[0] + 946684800, unit='s')
    print(f"Seconds from 2000 conversion: {test_s_2000}")
except:
    print("Seconds from 2000 conversion failed") 