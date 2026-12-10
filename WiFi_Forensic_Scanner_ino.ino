
#include <WiFi.h>

void setup() {
  Serial.begin(115200);
  delay(2000);

  WiFi.mode(WIFI_STA);
  WiFi.disconnect();

  Serial.println("ESP32-S3 Wi-Fi Forensic Scanner");
  Serial.println("Scanner Started");
}

void loop() {
  Serial.println("\nScanning Wi-Fi Networks...");

  int networks = WiFi.scanNetworks();

  Serial.print("Networks Found: ");
  Serial.println(networks);

  for (int i = 0; i < networks; i++) {

    Serial.print("SSID: ");
    Serial.println(WiFi.SSID(i));

    Serial.print("BSSID: ");
    Serial.println(WiFi.BSSIDstr(i));

    Serial.print("RSSI: ");
    Serial.print(WiFi.RSSI(i));
    Serial.println(" dBm");

    Serial.print("Channel: ");
    Serial.println(WiFi.channel(i));

    Serial.print("Security: ");

    if (WiFi.encryptionType(i) == WIFI_AUTH_OPEN) {
      Serial.println("Open");
    } else {
      Serial.println("Secured");
    }

    Serial.println("----------------------");
  }

  WiFi.scanDelete();

  delay(5000);
}

