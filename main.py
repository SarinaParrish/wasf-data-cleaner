import os
import glob
import pandas as pd

DATA_DIR = "data"

def load_all_csvs(path):
    files = glob.glob(os.path.join(path, "*.csv"))
    if not files:
        print(f"No CSV files found in ./{path}. Put your WASF CSVs there.")
        return pd.DataFrame()
    frames = []
    for f in files:
        try:
            df = pd.read_csv(f)
            df["__source"] = os.path.basename(f)
            frames.append(df)
        except Exception as e:
            print(f"Skipping {f}: {e}")
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()

def basic_clean(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df
    # Safe renames if present (no-ops otherwise)
    df = df.rename(columns={
        "min_temp": "min_temp",
        "max_temp": "max_temp",
        "precip": "precip_mm",
        "date": "date"
    })
    # Drop rows that are entirely NA across key numeric cols
    key_cols = [c for c in ["min_temp", "max_temp", "precip_mm"] if c in df.columns]
    if key_cols:
        df = df.dropna(subset=key_cols, how="all")
    # Trim whitespace in object columns
    for c in df.select_dtypes(include="object").columns:
        df[c] = df[c].astype(str).str.strip()
    return df

def summarize(df: pd.DataFrame):
    if df.empty:
        print("Nothing to summarize yet.")
        return
    print("Shape after clean:", df.shape)
    print("\nColumns:", list(df.columns))
    print("\nQuick describe():")
    print(df.describe(include="all", datetime_is_numeric=True).transpose().head(12))

def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    df = load_all_csvs(DATA_DIR)
    df_clean = basic_clean(df)
    summarize(df_clean)

    if not df_clean.empty:
        out = "combined_clean.csv"
        df_clean.to_csv(out, index=False)
        print(f"\nSaved cleaned file -> {out}")

if __name__ == "__main__":
    main()
