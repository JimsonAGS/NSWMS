# Nellai Smart Water Monitoring System

*Neerindri amayathu ulagu*

NSWMS combines river monitoring with an optional snapshot camera. Calibrate each sensor against known samples. The prototype pH estimate cannot establish drinking water safety.

```mermaid
flowchart TD
  A[ESP32] --> C[Adafruit IO]
  B[ESP8266] --> C
  A --> D[SMTP alerts]
  B --> D
  E[ESP32-CAM] --> F[Python detection notebook]
```

## Bring up one board at a time

Each sketch has a separate setup and loop. Copy each into its own Arduino sketch folder named after the file without the extension. Verify board pin aliases and voltage limits before wiring.

| Sketch | Signals | Libraries in addition to board core |
| --- | --- | --- |
| esp32.ino | Level A3, pH A0 | Adafruit IO Arduino, ESP Mail Client |
| temp_hum_io.ino (ESP8266) | Flow D2, DHT11 GPIO 2, TDS A0 | Same plus Adafruit DHT sensor library |
| objectdetection.ino | AI Thinker ESP32-CAM | esp32cam |

1. Copy secrets.h.example to secrets.h in each folder. Fill in Wi-Fi details. Sensor nodes also require Adafruit IO credentials, a fresh SMTP app password, sender and test recipient. Copy config.h.example to config.h for these two nodes.
2. Create the following feeds in Adafruit IO and verify their keys. Here is a synthetic sample.

```json
{"water_level":1200,"pH":7.1,"temperature":26,"humidity":65,"water_current":3,"TDS":230}
```

3. Compile and upload each sketch separately. Compare the serial monitor and dashboard with known inputs. The first node alerts above 1600 raw level units or at zero calculated pH. The second alerts above 35 °C, below 50% humidity or above 800 estimated TDS. Persistent conditions may send repeated email.
4. Keep the unauthenticated camera on an isolated trusted network. Test /cam-lo.jpg in a browser. Set NSWMS_CAMERA_URL to the full snapshot URL before starting Jupyter. The notebook uses OpenCV, NumPy, matplotlib and cvlib with its model dependencies.

## Original project images

![Screenshot (26)](https://user-images.githubusercontent.com/99163376/165548692-51f49230-2f06-421f-9d04-5b41cf62ac95.png)

![nswms](https://user-images.githubusercontent.com/99163376/170437369-8aad02bc-422e-4eb6-96dd-ef23343b25ee.jpg)

## License

The original source code and documentation are available under the [MIT License](LICENSE). This grant excludes media, presentations and third-party materials. Third-party components retain their own licenses.
