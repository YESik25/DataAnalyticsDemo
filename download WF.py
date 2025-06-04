# Installation: pip install simfin
# import simfin package
import simfin as sf
import pandas as pd

# Set your API-key for downloading data.
sf.set_api_key('3cb06a54-7e4e-49c6-86a2-2f249081d1e8')

# Set the local directory where data-files are stored.
# The directory will be created if it does not already exist.
sf.set_data_dir('simfindata')

df1 = sf.load_income(variant='annual-full')
df2 = sf.load_income(variant='ttm-full')
df3 = sf.load_balance(variant='annual')
df4 = sf.load_balance(variant='ttm-full')
df5 = sf.load_cashflow(variant='annual-full')
df6 = sf.load_cashflow(variant='ttm-full')

# Print the first rows of the data.
print(df1.head())
print(df2.head())
print(df3.head())
print(df4.head())
print(df5.head())
print(df6.head())