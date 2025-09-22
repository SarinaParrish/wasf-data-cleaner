import pandas as pd

# Load file without assuming a header row
df = pd.read_csv('recidivism_combined.csv', header=None)

# Drop rows that are just repeated column labels (the ones that say "County of Conviction", etc.)
df = df[~df[0].str.contains("County", na=False)]

# Reset index after dropping rows
df.reset_index(drop=True, inplace=True)

# Rename the 10 columns manually
df.columns = [
    "County",
    "2015_Total", "2015_Return_Rate",
    "2016_Total", "2016_Return_Rate",
    "2017_Total", "2017_Return_Rate",
    "Extra1", "Extra2", "Extra3"
]

# Drop the 3 extra junk columns at the end
df = df.drop(columns=["Extra1", "Extra2", "Extra3"])

# Clean percentage signs and convert return rates to float
for col in ["2015_Return_Rate", "2016_Return_Rate", "2017_Return_Rate"]:
    df[col] = df[col].astype(str).str.replace('%', '').str.strip()
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Preview cleaned data
print(df.head())

# Save cleaned file
df.to_csv('recidivism_cleaned.csv', index=False)
print("\n Cleaned file saved as 'recidivism_cleaned.csv'")