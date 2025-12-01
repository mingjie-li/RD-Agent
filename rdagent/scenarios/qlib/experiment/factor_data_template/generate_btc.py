import yfinance as yf
import pandas as pd

# Download BTC-USD data
data = yf.download(tickers='BTC-USD', period='1d', interval='1m')

# Rename columns to match the existing data format
data.rename(columns={'Open': '$open', 'High': '$high', 'Low': '$low', 'Close': '$close', 'Volume': '$volume'}, inplace=True)

# Add a dummy factor column
data['$factor'] = 1.0

# Add instrument column
data['instrument'] = 'BTC-USD'

# Set index
data = data.set_index([data.index, 'instrument'])
data.index.names = ['datetime', 'instrument']


# Save to HDF5
data.to_hdf("./btc_per_minute.h5", key="data")
print("BTC per minute data downloaded and saved to btc_per_minute.h5")
