
import pandas as pd
from pathlib import Path

# Locate project folder
PROJECT_FOLDER = Path(__file__).resolve().parents[1]
DATA_FOLDER = PROJECT_FOLDER / "data"

# Load cleaned dataset
df = pd.read_csv(DATA_FOLDER / "cleaned_data.csv")

print("\n========== URBAN PULSE DATA ANALYSIS ==========\n")

# 1. Total requests
print("1. Total Service Requests:", len(df))

# 2. Most common complaints
print("\n2. Top 10 Complaint Types:")
print(df["complaint_type"].value_counts().head(10))

# 3. Requests by borough
print("\n3. Requests by Borough:")
print(df["borough"].value_counts())

# 4. Requests by agency
print("\n4. Requests by Agency:")
print(df["agency"].value_counts().head(10))

# 5. Average resolution time
average_time = df["resolution_hours"].mean()
print("\n5. Average Resolution Time (hours):", round(average_time, 2))

# 6. Request status
print("\n6. Request Status:")
print(df["status"].value_counts())

# Save analysis summary
summary_file = DATA_FOLDER / "analysis_summary.txt"

with open(summary_file, "w", encoding="utf-8") as file:
    file.write("URBAN PULSE - DATA ANALYSIS\n")
    file.write(f"Total Requests: {len(df)}\n")
    file.write("\nTop Complaint Types:\n")
    file.write(df["complaint_type"].value_counts().head(10).to_string())
    file.write("\n\nRequests by Borough:\n")
    file.write(df["borough"].value_counts().to_string())
    file.write("\n\nRequests by Agency:\n")
    file.write(df["agency"].value_counts().head(10).to_string())
    file.write(f"\n\nAverage Resolution Time: {average_time:.2f} hours\n")

print("\nAnalysis completed successfully!")
print("Summary saved to:", summary_file)
