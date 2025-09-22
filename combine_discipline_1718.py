import pandas as pd

# Load both cleaned parts
df_ah = pd.read_csv("discipline_1718_ah_final.csv")
df_iz = pd.read_csv("discipline_1718_iz_final.csv")

# Combine A–Z
df_combined = pd.concat([df_ah, df_iz], ignore_index=True)

# Preview
print(":white_check_mark: Combined shape:", df_combined.shape)
print(":mag: Sample rows:")
print(df_combined.head())

# Save final statewide file
df_combined.to_csv("discipline_2017_2018_combined.csv", index=False)
print("\n:white_check_mark: Full dataset saved as 'discipline_2017_2018_combined.csv'")