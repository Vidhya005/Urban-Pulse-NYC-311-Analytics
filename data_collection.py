
import requests
import pandas as pd
from pathlib import Path

# NYC 311 dataset API
API_URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

# Find the Urban-Pulse project folder
PROJECT_FOLDER = Path(__file__).resolve().parents[1]
DATA_FOLDER = PROJECT_FOLDER / "data"
DATA_FOLDER.mkdir(exist_ok=True)

# Columns we need
columns = [
    "unique_key",
    "created_date",
    "closed_date",
    "agency",
    "complaint_type",
    "descriptor",
    "status",
    "borough",
    "incident_zip",
    "latitude",
    "longitude"
]

print("Starting NYC 311 data collection...")

params = {
    "$select": ",".join(columns),
    "$limit": 10000,
    "$order": "unique_key DESC"
}

response = requests.get(API_URL, params=params, timeout=120)
response.raise_for_status()

records = response.json()

df = pd.DataFrame(records)

# Save the data
output_file = DATA_FOLDER / "raw_data.csv"
df.to_csv(output_file, index=False)

print("Data collection completed!")
print("Total records:", len(df))
print("Saved file:", output_file)
