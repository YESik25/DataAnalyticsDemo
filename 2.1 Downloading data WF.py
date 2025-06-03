import simfin as sf
from simfin.names import *

# Set your API-key for downloading data.
# Replace YOUR_API_KEY with your actual API-key.
sf.set_api_key('3cb06a54-7e4e-49c6-86a2-2f249081d1e8')

# Set the local directory where data-files are stored.
# The dir will be created if it does not already exist.
sf.set_data_dir('simfindata/')

# Load the annual Income Statements for all companies in the US.
# The data is automatically downloaded if you don't have it already.
df = sf.load_income(variant='annual', market='us')

# Print all Revenue and Net Income for Microsoft (ticker MSFT).
print(df.loc['MSFT', [REVENUE, NET_INCOME]])


import requests
import pandas as pd

url = "https://backend.simfin.com/api/v3/companies/prices/verbose?ticker=AAPL&ratios=true&asreported=false&start=2015-01-01&end=2024-12-31"

headers = {
    "accept": "application/json",
    "Authorization": "3cb06a54-7e4e-49c6-86a2-2f249081d1e8"
}

response = requests.get(url, headers=headers)
data = response.json()
df_prices = pd.DataFrame(data['data'])
df_prices.to_csv('AAPL_prices.csv', index=False)
print(response.text)
print(df_prices.info())
print(df_prices.head())