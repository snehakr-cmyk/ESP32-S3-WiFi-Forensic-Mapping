# ESP32-S3 Based Wi-Fi Signal Strength Forensic Mapping System

## Introduction
This project uses an ESP32-S3 development board to scan nearby Wi-Fi networks and collect wireless network information at different indoor locations. Python is used to store, analyse and visualize the collected data.

## Objectives
- Scan nearby Wi-Fi networks using ESP32-S3.
- Collect SSID, BSSID, RSSI, channel and security status.
- Record Wi-Fi readings at four indoor locations.
- Store collected information in CSV format.
- Verify file integrity using SHA-256 hashing.
- Analyse and visualize Wi-Fi signal strength.

## Hardware Requirements
- ESP32-S3 DevKitC WROOM-1 N16R8
- USB cable
- Computer or laptop
- Breadboard (supporting platform)

## Software Requirements
- Arduino IDE
- Python 3.14
- PySerial
- Pandas
- Matplotlib
- Seaborn

## Methodology
1. Connect the ESP32-S3 to the computer using a USB cable.
2. Upload the Wi-Fi scanning program through Arduino IDE.
3. Scan nearby wireless networks and collect network details.
4. Use Python to receive and store the readings in a CSV file.
5. Calculate and verify the SHA-256 hash of the original CSV file.
6. Analyse the collected data and generate graphs and a heatmap.

## Data Collection Locations
- Room 1
- Room 2
- Kitchen
- Hall

## Analysis and Results
Python is used to analyse the collected Wi-Fi data and generate:
- Network count graph
- Average RSSI graph
- RSSI distribution box plot
- Wi-Fi signal strength heatmap
- Location summary

The analysis compares network availability and signal strength across the four indoor locations.

## Project Files
- `WiFi_Forensic_Scanner.ino` – ESP32-S3 Wi-Fi scanning program.
- `wifi_data_collection.py` – Python data collection program.
- `wifi_data_analysis.py` – Python data analysis program.

## Note
This project collects Wi-Fi network metadata for educational and forensic analysis. It does not capture packet contents or identify individual users.
