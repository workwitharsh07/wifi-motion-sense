# 📡 WiFi Motion Sense

### Camera-Free Wi-Fi RF Motion & Presence Sensing

**WiFi Motion Sense** is an experimental RF sensing project that uses changes in Wi-Fi signal strength to detect **motion and presence** without using a camera.

The project combines **ESP32 + ESP8266**, a **Python Flask server**, and a **real-time web dashboard** to visualize the sensing data.

---

## ✨ Features

- 📡 Wi-Fi RF motion sensing
- 🚫 No camera required
- 🧠 Real-time RSSI signal processing
- 👤 Presence detection
- 📊 Motion score monitoring
- 📈 Live sensor data
- 🧭 Movement direction estimation
- 📍 Position estimation
- 📶 ESP32 + ESP8266 support
- 🌐 Flask web server
- 💻 Real-time web dashboard
- 🔌 Local network operation
- ⚡ No cloud service required
- 🛠️ Easy to customize

---

# 🧠 How It Works

The sensing boards monitor Wi-Fi signal changes and send the data to the local Python server.

```text
       Wi-Fi Environment
              │
      ┌───────┴───────┐
      ▼               ▼
   ESP32           ESP8266
  Sensor A         Sensor B
      │               │
      └───────┬───────┘
              │
              ▼
        Flask Server
              │
              ▼
       Motion Analysis
              │
              ▼
       Web Dashboard
```

The system analyzes changes in Wi-Fi signal behavior to estimate movement and presence.

---

# 📦 Project Structure

```text
WiFi-Motion-Sense/
│
├── ESP32/
│   └── ESP32.ino
│
├── ESP8266/
│   └── ESP8266.ino
│
├── Server/
│   ├── app.py
│   ├── requirements.txt
│   └── templates/
│       └── index.html
│
├── README.md
└── LICENSE
```

---

# 🛠️ What You Need

| Component | Quantity |
|---|:---:|
| ESP32 Development Board | 1 |
| ESP8266 Development Board | 1 |
| Wi-Fi Router / Access Point | 1 |
| Computer | 1 |
| USB Cables | As Required |

> For the complete setup, use both the ESP32 and ESP8266 sensing nodes.

---

# 💻 Software Required

Install the following:

- Arduino IDE
- ESP32 Board Package
- ESP8266 Board Package
- Python 3
- A modern web browser

The Python dependencies are included in:

```text
Server/requirements.txt
```

---

# 🚀 QUICK START

Follow these steps in order.

```text
1. Download the project
2. Configure the ESP32
3. Configure the ESP8266
4. Install Python requirements
5. Start the Flask server
6. Upload the firmware
7. Open the dashboard
8. Test motion detection
```

---

# 1️⃣ Download the Project

Download the repository as a ZIP file.

Extract the ZIP.

Open the project folder:

```text
WiFi-Motion-Sense/
```

---

# 2️⃣ Configure ESP32

Open:

```text
ESP32/ESP32.ino
```

Find:

```cpp
const char* ssid="your-wifi-name";
const char* password="wifi-password";
```

Replace these with your Wi-Fi details.

Example:

```cpp
const char* ssid="MyWiFi";
const char* password="MyPassword";
```

---

## 🌐 Configure Server IP

Find:

```cpp
const char* serverURL="http://192.168.137.1:5000/api/esp32";
```

Replace the IP address with the IP address of the computer running the Flask server.

Example:

```cpp
const char* serverURL="http://192.168.1.100:5000/api/esp32";
```

### ⚠️ Important

The ESP32 and the computer running the server must be able to communicate over the network.

---

## 🆔 Sensor ID

The ESP32 uses a sensor ID.

Example:

```cpp
const char* SENSOR_ID="ESP32_A";
```

You can keep this value or change it.

For multiple sensors, use unique IDs.

Example:

```text
ESP32_A
ESP8266_B
```

---

# 3️⃣ Configure ESP8266

Open:

```text
ESP8266/ESP8266.ino
```

Configure the Wi-Fi and server settings required by the firmware.

The ESP8266 sends its sensor information to the Flask server.

The server endpoint for the ESP8266 is:

```text
/api/esp8266
```

---

# 4️⃣ Install Python Requirements

Open the `Server` folder.

Open a terminal inside the folder.

Run:

```bash
pip install -r requirements.txt
```

If your computer uses `python3`, you can use:

```bash
python3 -m pip install -r requirements.txt
```

---

# 5️⃣ Start the Flask Server

Inside the `Server` folder, run:

```bash
python app.py
```

The server uses:

```text
Port: 5000
```

Keep the server running while using the project.

---

# 6️⃣ Upload ESP32 Firmware

Open Arduino IDE.

Open:

```text
ESP32/ESP32.ino
```

Select your ESP32 board:

```text
Tools → Board
```

Select the correct COM port:

```text
Tools → Port
```

Then:

1. Compile the code.
2. Upload the code.
3. Open Serial Monitor.
4. Set the baud rate to **115200**.
5. Check the Wi-Fi connection.
6. Check the server connection.

---

# 7️⃣ Upload ESP8266 Firmware

Open:

```text
ESP8266/ESP8266.ino
```

Select the correct ESP8266 board.

Select the correct COM port.

Then:

1. Compile the code.
2. Upload the code.
3. Open Serial Monitor.
4. Check the Wi-Fi connection.
5. Check the server connection.

---

# 8️⃣ Open the Dashboard

Once the Flask server is running, open a web browser.

Enter:

```text
http://YOUR_SERVER_IP:5000
```

Example:

```text
http://192.168.1.100:5000
```

The WiFi Motion Sense dashboard should now open.

---

# 📊 Dashboard

The dashboard provides real-time information from the sensing system.

You can view information such as:

- 📡 Sensor status
- 📶 RSSI
- 📈 Signal changes
- 🧠 Motion
- 👤 Presence
- 📊 Motion confidence
- 🧭 Direction
- 📍 Position
- 🔢 Motion events
- 🔌 Sensor connection status

---

# 🧠 Motion Detection

The ESP32 processes Wi-Fi signal changes using multiple signal-processing stages.

```text
Raw RSSI
   │
   ▼
Signal Filtering
   │
   ▼
Baseline
   │
   ▼
Signal Deviation
   │
   ▼
Signal Variance
   │
   ▼
Motion Score
   │
   ▼
Presence Detection
```

The final motion value is used to estimate whether meaningful movement is occurring.

---

# 🎯 Calibration

When the ESP32 starts, it establishes a baseline for the current Wi-Fi environment.

For the best results:

- Keep the environment relatively still.
- Avoid unnecessary movement during startup.
- Allow the calibration process to complete.

After calibration, the system begins normal motion analysis.

---

# 📡 RSSI

RSSI means:

**Received Signal Strength Indicator**

Example:

```text
-50 dBm
-52 dBm
-55 dBm
-58 dBm
```

When the surrounding environment changes, the Wi-Fi signal can also change.

WiFi Motion Sense analyzes these changes for experimental motion sensing.

---

# 🧭 Direction & Position

When multiple sensing nodes are used, the system can estimate:

```text
Direction
Position
Movement
Activity
```

These values are intended for **experimental visualization**.

Accuracy depends heavily on:

- Sensor placement
- Distance
- Wi-Fi environment
- RF interference
- Room layout
- Movement
- Signal stability

---

# 🌐 Server Communication

The sensing nodes communicate with the Flask server using HTTP and JSON.

```text
ESP32
  │
  │ POST /api/esp32
  ▼
Flask Server
  ▲
  │ POST /api/esp8266
  │
ESP8266
```

The dashboard receives processed information from the server.

---

# 📡 ESP32 Endpoint

The ESP32 sends data to:

```text
POST /api/esp32
```

Example server URL:

```text
http://YOUR_SERVER_IP:5000/api/esp32
```

---

# 📡 ESP8266 Endpoint

The ESP8266 sends data to:

```text
POST /api/esp8266
```

---

# 📊 Dashboard Data

The system can work with information such as:

```text
RSSI
Filtered RSSI
Baseline
Deviation
Variance
Motion
Presence
Motion Events
Sensor Status
Position
Direction
```

The exact values depend on the current environment and sensor conditions.

---

# ⚙️ Customization

You can customize the project from the included source files.

### ESP32

```text
ESP32/ESP32.ino
```

You can configure:

- Wi-Fi
- Server IP
- Sensor ID
- Sampling
- Filtering
- Calibration
- Motion sensitivity

### ESP8266

```text
ESP8266/ESP8266.ino
```

You can configure the settings provided by the firmware.

### Server

```text
Server/app.py
```

Used for:

- Sensor data
- Server logic
- Motion processing
- Sensor status
- API handling

### Dashboard

```text
Server/templates/index.html
```

Used for:

- Dashboard layout
- Visual design
- Sensor information
- Motion display
- Charts
- JavaScript

---

# 🧪 First Test

After completing the setup:

1. Start the Flask server.
2. Power the ESP32.
3. Power the ESP8266.
4. Wait for both sensors to connect.
5. Open the dashboard.
6. Keep the environment still.
7. Move within the sensing area.
8. Watch the RSSI change.
9. Watch the motion value.
10. Check the presence and activity status.

---

# 💡 Tips for Better Results

For more stable results:

- Keep the router in a fixed position.
- Keep sensors in fixed positions.
- Allow calibration to complete.
- Avoid unnecessary RF interference.
- Test in the same environment.
- Experiment with different sensor positions.
- Use controlled movement during testing.

---

# ❓ Troubleshooting

### Dashboard does not open

Check:

```text
✓ Flask server is running
✓ Correct server IP
✓ Port 5000
✓ Computer firewall
```

---

### ESP32 does not connect

Check:

```text
✓ Wi-Fi name
✓ Wi-Fi password
✓ ESP32 power
✓ Correct board
✓ Correct COM port
```

---

### ESP8266 does not connect

Check:

```text
✓ Wi-Fi settings
✓ Server IP
✓ ESP8266 power
✓ Correct board
✓ Correct COM port
```

---

### Sensor shows offline

Check:

```text
✓ Sensor is powered
✓ Sensor is connected to Wi-Fi
✓ Flask server is running
✓ Server IP is correct
✓ Network connection is available
```

---

### Motion detection is unstable

Try:

```text
✓ Recalibrate the environment
✓ Keep sensors stationary
✓ Reduce RF interference
✓ Change sensor positions
✓ Test controlled movement
```

---

### Server does not start

Check:

```text
✓ Python is installed
✓ requirements.txt was installed
✓ app.py is being run from the Server folder
```

---

# ⚠️ Important Notes

Wi-Fi RF sensing is highly dependent on the environment.

Results can change because of:

- Walls
- Furniture
- People
- Router position
- Sensor position
- Distance
- Wi-Fi traffic
- RF interference
- Other wireless devices

Therefore, motion, presence, direction, and position should be considered **experimental estimates**.

This project is intended for:

- Education
- Electronics
- Robotics
- IoT
- RF experimentation
- Development
- Research

It is **not a safety-critical or precision radar system**.

---

# 🔐 Privacy & Responsible Use

Use this project responsibly.

Do not use the system to monitor people or private spaces without appropriate authorization.

Always follow applicable laws and privacy requirements.

---

# 📚 Technologies Used

- ESP32
- ESP8266
- Arduino IDE
- C++
- Python
- Flask
- HTML
- CSS
- JavaScript
- Wi-Fi
- RSSI
- HTTP
- JSON
- RF Signal Processing

---

# 📦 Complete Package

The ZIP package contains the complete project:

```text
ESP32/
ESP8266/
Server/
README.md
LICENSE
```

You can download the ZIP, extract it, configure your Wi-Fi and server IP, and follow the setup steps above.

---

# ⭐ Support

If you find **WiFi Motion Sense** useful, consider giving the repository a ⭐ Star.

Your support helps **LifeTronix** continue creating open-source projects in:

- 🤖 Robotics
- 📡 RF & Wi-Fi
- ⚡ ESP32
- 📶 ESP8266
- 🌐 IoT
- 🔧 Electronics

---

# 📄 License

This project is licensed under the **MIT License**.

See the `LICENSE` file for details.

---

<p align="center">

### 📡 WiFi Motion Sense

**RF Motion • Presence • Direction**

Made with ❤️ by <strong>LifeTronix</strong>

</p>
