
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ---------------------------------
# 1. PROJECT FOLDER
# ---------------------------------

PROJECT_FOLDER = Path(__file__).resolve().parent

INPUT_FILE = PROJECT_FOLDER / "wifi_analysis_copy.csv"

OUTPUT_FOLDER = PROJECT_FOLDER / "analysis_outputs"

OUTPUT_FOLDER.mkdir(exist_ok=True)

print("ESP32-S3 Wi-Fi Forensic Data Analysis")
print("--------------------------------------")

# ---------------------------------
# 2. CHECK CSV FILE
# ---------------------------------

if not INPUT_FILE.exists():
    print("ERROR: CSV file not found!")
    print("Expected file location:", INPUT_FILE)
    raise SystemExit

df = pd.read_csv(INPUT_FILE)

print("\nCSV file loaded successfully!")
print("Total records:", len(df))

# ---------------------------------
# 3. CLEAN AND PREPARE DATA
# ---------------------------------

df.columns = df.columns.str.strip()

required_columns = [
    "Timestamp",
    "Location",
    "SSID",
    "BSSID",
    "RSSI_dBm",
    "Channel",
    "Security"
]

missing = [
    column for column in required_columns
    if column not in df.columns
]

if missing:
    print("Missing columns:", missing)
    raise SystemExit

df["RSSI_dBm"] = pd.to_numeric(
    df["RSSI_dBm"], errors="coerce"
)

df["Location"] = df["Location"].astype(str).str.strip()

df = df.dropna(
    subset=["Location", "BSSID", "RSSI_dBm"]
)

if df.empty:
    print("ERROR: No valid Wi-Fi records found.")
    raise SystemExit

print("Data cleaning completed!")
print("\nLocations found:")
print(df["Location"].value_counts())

# ---------------------------------
# 4. NETWORK COUNT BY LOCATION
# ---------------------------------

network_count = df.groupby(
    "Location"
)["BSSID"].nunique()

print("\nUnique Wi-Fi Networks by Location:")
print(network_count)

plt.figure(figsize=(8, 5))

network_count.plot(kind="bar")

plt.title("Unique Wi-Fi Networks by Location")
plt.xlabel("Indoor Location")
plt.ylabel("Number of Unique Networks")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    OUTPUT_FOLDER / "network_count.png",
    dpi=300
)

plt.show()

# ---------------------------------
# 5. AVERAGE RSSI BY LOCATION
# ---------------------------------

average_rssi = df.groupby(
    "Location"
)["RSSI_dBm"].mean()

print("\nAverage RSSI by Location:")
print(average_rssi.round(2))

plt.figure(figsize=(8, 5))

average_rssi.plot(kind="bar")

plt.title("Average Wi-Fi Signal Strength by Location")
plt.xlabel("Indoor Location")
plt.ylabel("Average RSSI (dBm)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    OUTPUT_FOLDER / "average_rssi.png",
    dpi=300
)

plt.show()

# ---------------------------------
# 6. RSSI DISTRIBUTION
# ---------------------------------

plt.figure(figsize=(9, 5))

sns.boxplot(
    data=df,
    x="Location",
    y="RSSI_dBm"
)

plt.title("Wi-Fi Signal Strength Distribution")
plt.xlabel("Indoor Location")
plt.ylabel("RSSI (dBm)")
plt.tight_layout()

plt.savefig(
    OUTPUT_FOLDER / "rssi_distribution.png",
    dpi=300
)

plt.show()

# ---------------------------------
# 7. WI-FI SIGNAL STRENGTH HEATMAP
# ---------------------------------

heatmap_data = df.pivot_table(
    index="BSSID",
    columns="Location",
    values="RSSI_dBm",
    aggfunc="mean"
)

plt.figure(figsize=(12, 8))

sns.heatmap(
    heatmap_data,
    annot=True,
    fmt=".1f",
    cmap="YlGnBu",
    linewidths=0.5
)

plt.title("Wi-Fi Signal Strength Heatmap")
plt.xlabel("Indoor Location")
plt.ylabel("Wi-Fi Access Point (BSSID)")

plt.tight_layout()

plt.savefig(
    OUTPUT_FOLDER / "wifi_heatmap.png",
    dpi=300
)

plt.show()

# ---------------------------------
# 8. LOCATION SUMMARY
# ---------------------------------

summary = df.groupby("Location").agg(
    Total_Readings=("BSSID", "count"),
    Unique_Networks=("BSSID", "nunique"),
    Average_RSSI=("RSSI_dBm", "mean"),
    Minimum_RSSI=("RSSI_dBm", "min"),
    Maximum_RSSI=("RSSI_dBm", "max")
)

summary = summary.round(2)

print("\nFINAL LOCATION SUMMARY")
print(summary)

summary.to_csv(
    OUTPUT_FOLDER / "location_summary.csv"
)

# ---------------------------------
# 9. SAVE CLEANED ANALYSIS DATA
# ---------------------------------

df.to_csv(
    OUTPUT_FOLDER / "cleaned_wifi_data.csv",
    index=False
)

# ---------------------------------
# 10. COMPLETION MESSAGE
# ---------------------------------

print("\n--------------------------------------")
print("ANALYSIS COMPLETED SUCCESSFULLY!")
print("--------------------------------------")

print("\nGenerated files are saved in:")
print(OUTPUT_FOLDER)

print("\n1. network_count.png")
print("2. average_rssi.png")
print("3. rssi_distribution.png")
print("4. wifi_heatmap.png")
print("5. location_summary.csv")
print("6. cleaned_wifi_data.csv")
