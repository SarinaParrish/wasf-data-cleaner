import pandas as pd

# Load directly from the raw I-Z Excel file
df = pd.read_excel("sesir1718i-z.xls", skiprows=1)

# Drop empty columns
df.dropna(axis=1, how='all', inplace=True)

# Drop columns with "Unnamed" in header
df = df.loc[:, ~df.columns.str.contains("Unnamed")]

# Preview
print(":white_check_mark: Final columns:")
print(df.columns.tolist())
print("\n:mag: Sample rows:")
print(df.head())

# Save cleaned CSV
df.to_csv("discipline_1718_iz_final.csv", index=False)
print("\n:white_check_mark: Saved as discipline_1718_iz_final.csv")