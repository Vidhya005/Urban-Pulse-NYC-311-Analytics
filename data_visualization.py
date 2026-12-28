
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
PROJECT_FOLDER = Path(__file__).resolve().parents[1]
DATA_FOLDER = PROJECT_FOLDER / "data"
REPORT_FOLDER = PROJECT_FOLDER / "reports"

REPORT_FOLDER.mkdir(exist_ok=True)

# Load cleaned data
df = pd.read_csv(DATA_FOLDER / "cleaned_data.csv")

print("Creating Urban Pulse charts...")

# Chart 1: Top 10 complaints
complaints = df["complaint_type"].value_counts().head(10)

plt.figure(figsize=(12, 6))
complaints.plot(kind="bar", color="steelblue")
plt.title("Top 10 NYC 311 Complaints")
plt.xlabel("Complaint Type")
plt.ylabel("Number of Requests")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(REPORT_FOLDER / "top_complaints.png")
plt.close()

# Chart 2: Requests by borough
boroughs = df["borough"].value_counts()

plt.figure(figsize=(9, 6))
boroughs.plot(kind="bar", color="orange")
plt.title("NYC 311 Requests by Borough")
plt.xlabel("Borough")
plt.ylabel("Number of Requests")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(REPORT_FOLDER / "borough_requests.png")
plt.close()

# Chart 3: Requests by agency
agencies = df["agency"].value_counts().head(10)

plt.figure(figsize=(10, 6))
agencies.plot(kind="bar", color="seagreen")
plt.title("Top 10 Agencies by Request Volume")
plt.xlabel("Agency")
plt.ylabel("Number of Requests")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(REPORT_FOLDER / "agency_requests.png")
plt.close()

# Chart 4: Request status
statuses = df["status"].value_counts()

plt.figure(figsize=(8, 8))
statuses.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("NYC 311 Request Status")
plt.ylabel("")
plt.tight_layout()
plt.savefig(REPORT_FOLDER / "request_status.png")
plt.close()

print("All charts created successfully!")
print("Charts saved in the reports folder.")
