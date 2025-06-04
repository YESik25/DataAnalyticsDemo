# Installation: pip install simfin
# import simfin package
import simfin as sf
import pandas as pd

# Set your API-key for downloading data.
sf.set_api_key('3cb06a54-7e4e-49c6-86a2-2f249081d1e8')

# Set the local directory where data-files are stored.
# The directory will be created if it does not already exist.
sf.set_data_dir('simfindata')

# Download the data from the SimFin server and load into a Pandas DataFrame.
df = sf.load_companies(market='us')

# Print the first rows of the data.
print(df.head())