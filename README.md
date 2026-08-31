# 📡 WiFi Motion Sense

Detect motion and human presence without using a camera by analyzing changes in Wi-Fi RF signal strength. **WiFi Motion Sense** uses ESP32 and ESP8266 sensing nodes together with a Python Flask server and a real-time web dashboard to monitor and analyze Wi-Fi signal changes.

---

## ✨ Features

- 📡 Camera-free Wi-Fi RF motion sensing
- 🧠 Wi-Fi RSSI signal analysis
- 📊 Real-time RSSI monitoring
- 📈 Filtered RSSI visualization
- 🎯 Automatic signal baseline calibration
- 📉 Signal deviation analysis
- 📊 Variance monitoring
- 📐 Standard deviation calculation
- ⚡ Motion score calculation
- 👤 Presence detection
- 🔄 Adaptive baseline
- 📝 Motion event counting
- 📶 ESP32 sensor support
- 📶 ESP8266 sensor support
- 🌐 Python Flask server
- 📊 Real-time web dashboard
- 🔌 Sensor connection monitoring
- 📍 Sensor IP monitoring
- 🔄 Automatic dashboard updates
- 💻 Local-network operation
- 📱 Mobile-friendly dashboard
- 📚 Beginner-friendly project structure

---

## 🧠 How It Works

WiFi Motion Sense detects movement by observing changes in the surrounding Wi-Fi signal.

    Wi-Fi Router / Access Point
                │
                │
        Wireless RF Environment
                │
        ┌───────┴───────┐
        │               │
      ESP32          ESP8266
    Sensor Node      Sensor Node
        │               │
        └───────┬───────┘
                │
           RSSI Samples
                │
                ▼
        Signal Filtering
                │
                ▼
        Baseline Analysis
                │
                ▼
        Variance / Deviation
                │
                ▼
          Motion Score
                │
                ▼
        Presence Detection
                │
                ▼
           Flask Server
                │
                ▼
          Web Dashboard

The system does not require a camera. Instead, it observes changes in Wi-Fi signal behavior caused by movement in the environment.

---

## 🛠️ Hardware Required

| Component | Quantity |
|-----------|:--------:|
| ESP32 Development Board | 1 |
| ESP8266 Development Board | 1 |
| Wi-Fi Router / Access Point | 1 |
| Computer for Flask Server | 1 |
| USB Cable | As Required |

> You can test the project with a single sensor node first. Additional nodes can be used for multi-sensor experiments.

---

## 💻 Software Required

- Arduino IDE
- ESP32 Board Package
- ESP8266 Board Package
- Python 3
- Flask
- Flask-CORS
- Modern web browser

---

## 📂 Project Structure

    wifi-motion-sense/
    │
    ├── Server/
    │   ├── templates/
    │   │   └── index.html
    │   │
    │   ├── app.py
    │   └── requirements.txt
    │
    ├── esp32/
    │   └── esp32.ino
    │
    ├── esp8266/
    │   └── esp8266.ino
    │
    ├── LICENSE
    └── README.md

---

# 🚀 Getting Started

## 1️⃣ Download the Repository

Download the repository from GitHub.

After downloading, make sure the project contains:

    wifi-motion-sense/
    ├── Server/
    ├── esp32/
    ├── esp8266/
    ├── LICENSE
    └── README.md

---

# 📡 ESP32 Setup

## 2️⃣ Open the ESP32 Code

Open:

    esp32/esp32.ino

The ESP32 firmware collects Wi-Fi signal information and sends sensor data to the Flask server.

---

## 3️⃣ Configure Wi-Fi

Open the ESP32 firmware and locate the Wi-Fi configuration.

Example:

    const char* ssid = "YOUR_WIFI_NAME";
    const char* password = "YOUR_WIFI_PASSWORD";

Replace `YOUR_WIFI_NAME` with your Wi-Fi network name.

Replace `YOUR_WIFI_PASSWORD` with your Wi-Fi password.

---

## 4️⃣ Configure the Flask Server Address

The ESP32 needs the IP address of the computer running the Flask server.

Configure the server address in the ESP32 firmware.

Example:

    const char* serverURL = "http://YOUR_SERVER_IP:5000";

Replace `YOUR_SERVER_IP` with the local IP address of the computer running the Flask server.

Make sure the ESP32 and computer are connected to the same local network.

---

## 5️⃣ Upload ESP32 Firmware

Open Arduino IDE.

Select:

- ESP32 board
- Correct COM port

Open:

    esp32/esp32.ino

Compile the code and upload it to the ESP32.

Open the Serial Monitor and use the baud rate configured in the firmware.

---

# 📶 ESP8266 Setup

## 6️⃣ Open the ESP8266 Code

Open:

    esp8266/esp8266.ino

The ESP8266 firmware works as an additional Wi-Fi sensing node.

---

## 7️⃣ Configure Wi-Fi

Enter your Wi-Fi credentials.

Example:

    const char* ssid = "YOUR_WIFI_NAME";
    const char* password = "YOUR_WIFI_PASSWORD";

Use the same local network that the Flask server can access.

---

## 8️⃣ Configure the Server Address

Set the Flask server address in the ESP8266 firmware.

Example:

    const char* serverURL = "http://YOUR_SERVER_IP:5000";

Replace `YOUR_SERVER_IP` with the IP address of the computer running the Flask server.

---

## 9️⃣ Upload ESP8266 Firmware

Open Arduino IDE.

Select:

- ESP8266 board
- Correct COM port

Open:

    esp8266/esp8266.ino

Compile and upload the firmware.

---

# 🐍 Flask Server Setup

## 🔟 Open the Server Folder

Open:

    Server/

The folder contains:

    Server/
    ├── templates/
    │   └── index.html
    ├── app.py
    └── requirements.txt

---

## 1️⃣1️⃣ Install Python Requirements

The required Python packages are listed in:

    Server/requirements.txt

Install the dependencies listed in that file.

The server uses Flask for the web application and Flask-CORS for communication with the sensor nodes.

---

## 1️⃣2️⃣ Start the Flask Server

Open:

    Server/app.py

Run the Flask application.

Keep the server running while using the dashboard.

The Flask server receives sensor data and provides it to the web dashboard.

---

# 🌐 Web Dashboard

## 1️⃣3️⃣ Open the Dashboard

Open a web browser on a device connected to the same network.

Enter:

    http://YOUR_SERVER_IP:5000

Replace `YOUR_SERVER_IP` with the IP address of the computer running Flask.

The WiFi Motion Sense dashboard should now open.

---

# 📊 Dashboard

The dashboard provides real-time information from the sensing nodes.

It can display:

- 📡 Sensor name
- 🟢 Sensor connection status
- 📶 RSSI
- 📉 Filtered RSSI
- 🎯 Baseline
- 📊 Variance
- 📐 Standard deviation
- 📈 Signal deviation
- 🏃 Motion score
- 👤 Presence state
- 🔄 Calibration status
- 📝 Motion events
- 🌐 Sensor IP address

The dashboard automatically requests updated sensor information while the system is running.

---

# 🧠 Signal Processing

The sensing system processes Wi-Fi signal information through multiple stages.

    Raw RSSI
       │
       ▼
    RSSI Sampling
       │
       ▼
    Signal Filtering
       │
       ▼
    Filtered RSSI
       │
       ▼
    Baseline Comparison
       │
       ├──► Variance
       │
       ├──► Standard Deviation
       │
       ├──► Signal Deviation
       │
       └──► Signal Change
                │
                ▼
          Motion Analysis
                │
                ▼
           Motion Score
                │
                ▼
        Presence Detection

The exact calculations are implemented by the firmware.

---

# 🎯 Baseline Calibration

The system first establishes what the normal Wi-Fi environment looks like.

During calibration, the sensor collects signal samples and calculates a reference baseline.

    Wi-Fi Signal Samples
            │
            ▼
      Signal Statistics
            │
            ▼
          Baseline
            │
            ▼
    Future Signal Comparison

Future RSSI measurements can then be compared against the baseline to determine whether the environment has changed.

---

# 📈 RSSI Monitoring

RSSI means:

    Received Signal Strength Indicator

The sensor continuously observes Wi-Fi signal strength.

Example:

    RSSI
    -50 dBm
    -51 dBm
    -50 dBm
    -53 dBm
    -58 dBm
    -55 dBm

Changes in RSSI can indicate disturbances in the RF environment.

---

# 📊 Variance Analysis

The system evaluates how much the RSSI signal fluctuates.

A relatively stable environment may produce:

    -50
    -51
    -50
    -51
    -50

A disturbed environment may produce:

    -50
    -52
    -57
    -54
    -60

Variance and standard deviation provide statistical measurements of signal fluctuation.

---

# ⚡ Motion Score

The processed signal information is used to calculate a motion score.

Conceptually:

    Low Signal Disturbance
            │
            ▼
      Low Motion Score
            │
            ▼
    Stable Environment

and:

    High Signal Disturbance
            │
            ▼
     High Motion Score
            │
            ▼
      Possible Movement

The exact motion calculation is implemented in the firmware.

---

# 👤 Presence Detection

The system can use signal changes and motion analysis to determine whether the environment appears occupied or disturbed.

The dashboard can show the current presence state.

Example:

    PRESENCE
    ACTIVE

or:

    PRESENCE
    INACTIVE

The exact result depends on the signal-processing conditions used by the firmware.

---

# 🔄 Adaptive Baseline

The RF environment can naturally change over time.

The system can adapt its baseline during suitable stable periods.

    Initial Environment
            │
            ▼
      Initial Baseline
            │
            ▼
      Signal Monitoring
            │
            ▼
        Stable Period
            │
            ▼
      Baseline Adaptation

This allows the sensing system to adapt to gradual environmental changes.

---

# 📝 Motion Events

The sensing firmware maintains a motion-event count.

A motion event represents a detected signal disturbance that satisfies the configured motion-detection conditions.

The dashboard can display the number of detected motion events during the current session.

---

# 🔌 Sensor Connection

The dashboard monitors communication with the sensing nodes.

A connected sensor can appear as:

    🟢 ONLINE

If communication stops, the dashboard can indicate that the sensor is no longer responding.

This makes it easier to identify:

- Wi-Fi connection problems
- Sensor power problems
- Server communication problems
- Network configuration problems

---

# 🌐 API Communication

The sensor nodes communicate with the Flask server through the local network.

General communication flow:

    ESP32 / ESP8266
            │
            │ HTTP
            ▼
        Flask API
            │
            ▼
       Sensor Data
            │
            ▼
       Web Dashboard

Sensor measurements are transferred as structured data.

Example:

    {
      "name": "ESP32",
      "rssi": -55,
      "filtered_rssi": -54.7,
      "baseline": -54.5,
      "variance": 1.2,
      "deviation": 2.3,
      "motion": 0.18,
      "presence": true,
      "calibrated": true,
      "motion_events": 4,
      "ip": "192.168.1.100"
    }

The exact fields depend on the current firmware and Flask server implementation.

---

# 💻 How to Modify the Code

## ESP32 Firmware

Modify:

    esp32/esp32.ino

This file contains the ESP32 sensing firmware.

Possible areas to customize:

- Wi-Fi configuration
- Server address
- RSSI sampling
- Signal filtering
- Calibration
- Baseline processing
- Motion detection
- Presence detection
- Motion-event counting
- Update timing

---

## ESP8266 Firmware

Modify:

    esp8266/esp8266.ino

This file contains the ESP8266 sensing firmware.

Possible areas to customize:

- Wi-Fi configuration
- Server address
- RSSI sensing
- Signal processing
- Data transmission
- Update timing

---

## Flask Backend

Modify:

    Server/app.py

This file contains the Python Flask backend.

Possible areas to customize:

- API endpoints
- Sensor communication
- Sensor data handling
- Server-side processing
- Multiple sensor handling
- Dashboard data delivery

---

## Web Dashboard

Modify:

    Server/templates/index.html

This file contains the complete web dashboard.

Possible areas to customize:

- Dashboard layout
- Sensor cards
- Graphs
- Status indicators
- RSSI display
- Motion display
- Presence display
- JavaScript
- Real-time updates
- Dashboard styling

---

# ⚙️ Customization

You can customize:

- 📶 Wi-Fi settings
- 🌐 Flask server address
- 📊 RSSI sampling interval
- 🎯 Calibration duration
- 📉 Signal filtering
- 🎯 Baseline behavior
- ⚡ Motion sensitivity
- 👤 Presence threshold
- 📝 Motion event logic
- 📊 Dashboard layout
- 📈 Graph behavior
- 🔌 Sensor timeout
- 📡 Number of sensor nodes

---

# 🧪 Testing Procedure

For the first test:

1. Start the Flask server.
2. Power the ESP32.
3. Power the ESP8266 if using it.
4. Connect the sensor nodes to the same network as the server.
5. Wait for calibration to complete.
6. Open the web dashboard.
7. Confirm that sensor information is updating.
8. Keep the sensing environment still for a few seconds.
9. Move near the sensing area.
10. Observe the RSSI changes.
11. Observe the filtered RSSI.
12. Observe the motion score.
13. Observe the presence state.
14. Check the motion-event counter.

---

# ⚠️ Important Notes

Wi-Fi RF sensing is strongly affected by the surrounding environment.

Results can be influenced by:

- Router position
- Sensor position
- Distance between router and sensor
- Walls
- Furniture
- People
- Wi-Fi interference
- Bluetooth devices
- Other wireless devices
- Network traffic
- Changes in the environment

For better results:

- Keep the router position stable.
- Keep the sensor position stable.
- Allow calibration to finish.
- Avoid unnecessary RF interference.
- Test different sensor positions.
- Use a consistent environment when comparing results.

This project is intended for experimentation, learning, development, and research into Wi-Fi-based RF sensing.

It should not be treated as a dedicated radar or safety-critical sensing system.

---

# 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| Dashboard does not open | Make sure the Flask server is running and use the correct server IP |
| Sensor is offline | Check sensor power and Wi-Fi connection |
| No sensor data | Check the server IP configured in the firmware |
| RSSI is not changing | Check sensor/router placement and surrounding RF activity |
| Motion detection is unstable | Allow calibration to complete and reduce environmental interference |
| Presence detection is incorrect | Check the motion and presence parameters in the firmware |
| Server cannot receive data | Make sure the sensor and server are on the same network |
| Dashboard is not updating | Check the Flask server and browser connection |
| ESP32 upload fails | Verify the ESP32 board and COM port |
| ESP8266 upload fails | Verify the ESP8266 board package and COM port |
| Calibration does not complete | Check Wi-Fi connectivity and signal availability |
| Sensor connects but data is incorrect | Verify the firmware configuration and server endpoint |

---

# 📚 Technologies Used

- ESP32
- ESP8266
- Arduino IDE
- C++
- Python
- Flask
- Flask-CORS
- HTML
- CSS
- JavaScript
- Wi-Fi
- RSSI
- RF Signal Analysis
- Real-Time Data Visualization

---

# 🔮 Future Improvements

Possible future improvements include:

- 📡 Multi-sensor fusion
- 🧠 Machine-learning-based motion classification
- 🏠 Multi-room sensing
- 📍 Improved presence localization
- 🧭 Direction estimation
- 📊 Advanced RF visualization
- 🤖 Automatic environment learning
- 📈 Long-term signal analytics
- 🔗 Additional sensor platforms
- ⚡ Improved motion classification

---

# ⭐ Support

If you found this project useful, consider giving the repository a **⭐ Star**.

Your support helps **LifeTronix** create more open-source ESP32, ESP8266, IoT, robotics, and electronics projects.

---

# 📄 License

This project is licensed under the **MIT License**.

See the `LICENSE` file for details.

---

<p align="center">
Made with ❤️ by <strong>LifeTronix</strong>
</p>
