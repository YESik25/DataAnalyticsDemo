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
