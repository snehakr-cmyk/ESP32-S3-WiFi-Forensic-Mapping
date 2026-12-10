
import serial
import csv
import time
import os
from datetime import datetime

PORT = "COM7"
BAUD_RATE = 115200
OUTPUT_FILE = "wifi_location_data.csv"

location = input("Enter location (Room 1, Room 2, Kitchen, Hall): ")
duration = int(input("Enter collection duration in minutes: "))

file_exists = os.path.exists(OUTPUT_FILE)

ser = serial.Serial(PORT, BAUD_RATE, timeout=1)
time.sleep(2)
ser.reset_input_buffer()

saved_count = 0
record = {}

print("\nCollecting Wi-Fi data...")
print("Press Ctrl+C to stop if required.\n")

try:
    with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(OUTPUT_FILE) == 0:
            writer.writerow([
                "Timestamp",
                "Location",
                "SSID",
                "BSSID",
                "RSSI_dBm",
                "Channel",
                "Security"
            ])

        start_time = time.time()

        while time.time() - start_time < duration * 60:
            line = ser.readline().decode(
                "utf-8", errors="replace"
            ).strip()

            if line.startswith("SSID:"):
                record["SSID"] = line[5:].strip()

            elif line.startswith("BSSID:"):
                record["BSSID"] = line[6:].strip()

            elif line.startswith("RSSI:"):
                record["RSSI"] = line[5:].replace(
                    "dBm", ""
                ).strip()

            elif line.startswith("Channel:"):
                record["Channel"] = line[8:].strip()

            elif line.startswith("Security:"):
                record["Security"] = line[9:].strip()

            elif line.startswith("----------------"):
                if all(key in record for key in [
                    "SSID", "BSSID", "RSSI",
                    "Channel", "Security"
                ]):
                    timestamp = datetime.now().astimezone().isoformat(
                        timespec="seconds"
                    )

                    writer.writerow([
                        timestamp,
                        location,
                        record["SSID"],
                        record["BSSID"],
                        record["RSSI"],
                        record["Channel"],
                        record["Security"]
                    ])

                    file.flush()
                    saved_count += 1

                    print("Records saved:", saved_count)

                record = {}

except KeyboardInterrupt:
    print("\nCollection stopped by user.")

finally:
    ser.close()
    print("\nData collection finished.")
    print("Total records saved:", saved_count)
    print("CSV file:", OUTPUT_FILE)
