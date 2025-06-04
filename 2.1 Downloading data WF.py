import os
import pandas as pd

file_path = 'simfindata/us-shareprices-daily.csv'

# Check if file exists
if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
else:
    try:
        # Load the data
        df = pd.read_csv(file_path, sep=';', parse_dates=['Date'])
        print("File loaded successfully.")
    except Exception as e:
        print(f"Error reading or processing the file: {e}")
print(df.head())




# Installation: pip install simfin
# import simfin package
import simfin as sf

# Set your API-key for downloading data.
sf.set_api_key('3cb06a54-7e4e-49c6-86a2-2f249081d1e8')

# Set the local directory where data-files are stored.
# The directory will be created if it does not already exist.
sf.set_data_dir('simfindata/')

# Download the data from the SimFin server and load into a Pandas DataFrame.
df = sf.load_companies(market='us')

# Print the first rows of the data.
print(df.head())