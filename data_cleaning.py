
import pandas as pd
from pathlib import Path

# Project folders
PROJECT_FOLDER = Path(__file__).resolve().parents[1]
DATA_FOLDER = PROJECT_FOLDER / "data"

# Read collected data
input_file = DATA_FOLDER / "raw_data.csv"
df = pd.read_csv(input_file)

print("Starting data cleaning...")
print("Original records:", len(df))

# Remove duplicate records
df = df.drop_duplicates(subset=["unique_key"])

# Convert date columns
df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)
df["closed_date"] = pd.to_datetime(
    df["closed_date"], errors="coerce"
)

# Remove records without a creation date
df = df.dropna(subset=["created_date"])

# Clean text columns
text_columns = [
    "agency", "complaint_type", "descriptor",
    "status", "borough"
]

for column in text_columns:
    df[column] = df[column].fillna("Unknown").astype(str).str.strip()

# Calculate resolution time in hours
df["resolution_hours"] = (
    df["closed_date"] - df["created_date"]
).dt.total_seconds() / 3600

# Remove invalid negative resolution times
df.loc[df["resolution_hours"] < 0, "resolution_hours"] = None

# Save cleaned data
output_file = DATA_FOLDER / "cleaned_data.csv"
df.to_csv(output_file, index=False)

print("Data cleaning completed!")
print("Cleaned records:", len(df))
print("Saved file:", output_file)
