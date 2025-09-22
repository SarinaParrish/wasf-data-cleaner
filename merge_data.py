import pandas as pd
import os

# Folder path
folder_path = os.getcwd() # uses current folder where script runs

# CSV file names
files = ['recidivism_part1.csv', 'recidivism_part2.csv', 'recidivism_part3.csv']

# Load and combine
dfs = [pd.read_csv(os.path.join(folder_path, f)) for f in files]
combined_df = pd.concat(dfs, ignore_index=True)

# Print column names and first few rows
print("🧾 Columns:", combined_df.columns.tolist())
print("🔍 Preview:")
print(combined_df.head())

# Save merged CSV
combined_df.to_csv('recidivism_combined.csv', index=False)
print("\n✅ Merged file saved as 'recidivism_combined.csv'")