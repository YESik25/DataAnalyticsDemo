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


## Downloading company summary

import requests
import pandas as pd
import os

url = "https://backend.simfin.com/api/v3/companies/general/verbose"

headers = {
    "accept": "application/json",
    "Authorization": "3cb06a54-7e4e-49c6-86a2-2f249081d1e8"
}

response = requests.get(url, headers=headers)

# Parse JSON response
data = response.json()

# Ensure the directory exists
os.makedirs("simfindata", exist_ok=True)

# Convert to DataFrame and save as CSV in simfindata folder
df = pd.DataFrame(data)
df.to_csv("simfindata/companies_summary.csv", index=False)

print("Saved response to simfindata/companies_summary.csv")