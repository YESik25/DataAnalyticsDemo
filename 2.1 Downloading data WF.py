import os
import pandas as pd

file_path = 'simfindata/us-shareprices-daily.csv'

# Check if file exists
if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
else:
    try:
        # Load the data
        df = pd.read_csv(file_path, parse_dates=['Date'])
        print("File loaded successfully.")
        # Apply your criterion (example: keep rows where 'Close' > 100)
        filtered_df = df[pd.to_datetime(df['Date']) > pd.to_datetime('2014-12-31')]
        # Overwrite the original file with filtered data
#        filtered_df.to_csv(file_path, index=False)
#        print("Filtered data saved.")
    except Exception as e:
        print(f"Error reading or processing the file: {e}")
print(df.head())
