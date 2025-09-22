import pandas as pd

# Load the first file (adjust path if needed)
df = pd.read_excel("sesir1718a-h.xls")

# Show column names and first few rows
print("🧾 Column Names:")
print(df.columns.tolist())
print("\n First 5 Rows:")
print(df.head())