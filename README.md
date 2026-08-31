# 📡 WiFi Motion Sense

### Camera-Free Wi-Fi RF Motion & Presence Sensing

**WiFi Motion Sense** is an experimental RF sensing project that uses changes in Wi-Fi signal strength to detect **motion and presence without a camera**.

The project uses **ESP32 + ESP8266**, a **Python Flask server**, and a **real-time web dashboard** for monitoring and analyzing Wi-Fi signal changes.

---

## ✨ Features

- 📡 Wi-Fi RF motion sensing
- 🚫 Camera-free sensing
- 👤 Presence detection
- 📊 Real-time RSSI monitoring
- 🧠 Signal filtering and analysis
- 📈 Live motion data
- 📶 ESP32 + ESP8266 support
- 🌐 Python Flask server
- 💻 Real-time web dashboard
- 🔌 Local network operation
- 🌐 No cloud service required
- ⚡ No internet required for local operation
- 🛠️ Easy to customize

---

# 🧠 How It Works

The ESP32 and ESP8266 monitor changes in Wi-Fi signal strength.

The sensor data is sent to the Flask server, where it is processed and displayed on the web dashboard.

```text
        Wi-Fi Environment
                │
        ┌───────┴───────┐
        ▼               ▼
      ESP32          ESP8266
    Sensor A        Sensor B
        │               │
        └───────┬───────┘
                │
                ▼
          Flask Server
                │
                ▼
        Signal Processing
                │
                ▼
         Web Dashboard
```

The system analyzes changes in Wi-Fi signal behavior to estimate motion and presence.

---

# 📁 Project Structure

```text
WiFi-Motion-Sense/
│
├── esp32/
│   └── esp32.ino
│
├── esp8266/
│   └── esp8266.ino
│
├── Server/
│   ├── app.py
│   ├── requirements.txt
│   └── templates/
│       └── index.html
│
├── README.md
├── LICENSE
└── .gitignore
```

---

# 🛠️ Requirements

## Hardware

| Component | Quantity |
|-----------|:--------:|
| ESP32 Development Board | 1 |
| ESP8266 Development Board | 1 |
| Wi-Fi Router / Access Point | 1 |
| Computer | 1 |
| USB Cables | As Required |

---

## 💻 Software

Install:

- Arduino IDE
- ESP32 Board Package
- ESP8266 Board Package
- Python 3
- Modern web browser

The required Python packages are included in:

```text
Server/requirements.txt
```

---

# 🚀 Setup Guide

Follow the steps in order.

```text
1. Download the project
2. Configure the Flask server
3. Configure ESP32
4. Configure ESP8266
5. Install Python requirements
6. Start the Flask server
7. Upload ESP32 firmware
8. Upload ESP8266 firmware
9. Open the dashboard
10. Test motion detection
```

---

# 1️⃣ Download the Project

Download the project ZIP from GitHub.

Extract the ZIP file.

Open the extracted folder:

```text
WiFi-Motion-Sense/
```

You should see:

```text
esp32/
esp8266/
Server/
README.md
LICENSE
```

---

# 2️⃣ Configure the Flask Server

Open:

```text
Server/app.py
```

The Flask server handles communication with the ESP32 and ESP8266 and provides the dashboard.

The server uses port:

```text
5000
```

---

# 3️⃣ Configure ESP32

Open:

```text
esp32/esp32.ino
```

Find the Wi-Fi settings:

```cpp
const char* ssid="your-wifi-name";
const char* password="wifi-password";
```

Replace them with your own Wi-Fi details.

Example:

```cpp
const char* ssid="MyWiFi";
const char* password="MyPassword";
```

---

# 🌐 IMPORTANT — Configure Server IP

The ESP32 needs to know the IP address of the computer running the Flask server.

In the ESP32 code, find:

```cpp
const char* serverURL="http://YOUR_SERVER_IP:5000/api/esp32";
```

Replace:

```text
YOUR_SERVER_IP
```

with the **IPv4 address of your computer**.

### Windows

1. Open Command Prompt.
2. Type:

```text
ipconfig
```

3. Find:

```text
IPv4 Address
```

Example:

```text
IPv4 Address . . . . . : 192.168.1.100
```

Then change the ESP32 code to:

```cpp
const char* serverURL="http://192.168.1.100:5000/api/esp32";
```

> ⚠️ **Do not copy `192.168.1.100` unless it is your own computer's IP address. Every user's IP can be different.**

---

# 🆔 ESP32 Sensor ID

The ESP32 firmware contains a sensor ID:

```cpp
const char* SENSOR_ID="ESP32_A";
```

You can keep the default value.

For multiple sensors, make sure each sensor has a unique ID.

Example:

```text
ESP32_A
ESP32_B
```

---

# 4️⃣ Configure ESP8266

Open:

```text
esp8266/esp8266.ino
```

Configure the Wi-Fi settings according to the instructions in the firmware.

The ESP8266 communicates with the Flask server using:

```text
/api/esp8266
```

Your server address should use the IP address of the computer running Flask.

Example:

```text
http://192.168.1.100:5000/api/esp8266
```

> ⚠️ Replace `192.168.1.100` with your own computer's IPv4 address.

---

# 5️⃣ Install Python Requirements

Open the `Server` folder.

Install the required packages using:

```bash
pip install -r requirements.txt
```

If your system uses `python3`:

```bash
python3 -m pip install -r requirements.txt
```

---

# 6️⃣ Start the Flask Server

Inside the `Server` folder, run:

```bash
python app.py
```

The server runs on:

```text
Port 5000
```

Keep this window open while using the project.

---

# 7️⃣ Upload ESP32 Firmware

Open:

```text
esp32/esp32.ino
```

in Arduino IDE.

Select:

```text
Tools → Board
```

Choose your ESP32 board.

Then select:

```text
Tools → Port
```

Choose the correct COM port.

Upload the firmware.

After uploading, open:

```text
Serial Monitor
```

Set:

```text
115200 baud
```

Check that the ESP32 connects to Wi-Fi and communicates with the server.

---

# 8️⃣ Upload ESP8266 Firmware

Open:

```text
esp8266/esp8266.ino
```

in Arduino IDE.

Select the correct ESP8266 board.

Select the correct COM port.

Upload the firmware.

Open the Serial Monitor and check the connection.

---

# 9️⃣ Open the Dashboard

Once the Flask server is running, open a web browser.

Enter:

```text
http://YOUR_SERVER_IP:5000
```

Example:

```text
http://192.168.1.100:5000
```

The **WiFi Motion Sense** dashboard should now open.

---

# 📊 Dashboard

The dashboard provides real-time information from the sensing system.

Depending on the current system state, you can monitor:

- 📡 Sensor connection
- 📶 RSSI
- 📈 Filtered signal
- 📊 Signal deviation
- 📉 Signal variance
- 🧠 Motion score
- 👤 Presence
- 🔢 Motion events
- 📍 Sensor information

---

# 🧠 Motion Detection

The ESP32 processes the Wi-Fi signal through multiple stages.

```text
Raw RSSI
   │
   ▼
Median Filtering
   │
   ▼
Signal Smoothing
   │
   ▼
Baseline Calculation
   │
   ▼
Signal Deviation
   │
   ▼
Variance Analysis
   │
   ▼
Motion Score
   │
   ▼
Presence Detection
```

This processing helps reduce signal noise and identify meaningful changes.

---

# 🎯 Calibration

When the ESP32 starts, it performs an initial calibration.

During calibration:

- Keep the sensing area relatively still.
- Avoid unnecessary movement.
- Allow the calibration process to finish.

After calibration, the system begins normal motion and presence analysis.

---

# 📡 Understanding RSSI

RSSI stands for:

**Received Signal Strength Indicator**

Example readings:

```text
-45 dBm
-50 dBm
-55 dBm
-60 dBm
```

Changes in the Wi-Fi environment can cause the RSSI value to change.

WiFi Motion Sense analyzes these changes for experimental motion sensing.

---

# 🌐 Server Communication

The ESP32 and ESP8266 send sensor data to the Flask server.

```text
ESP32
  │
  │ /api/esp32
  ▼
Flask Server
  ▲
  │ /api/esp8266
  │
ESP8266
```

The dashboard receives the sensor information through the server.

---

# ⚙️ Customization

The project can be customized using the included source files.

### ESP32

```text
esp32/esp32.ino
```

You can customize:

- Wi-Fi settings
- Server IP
- Sensor ID
- Sampling interval
- Filtering
- Calibration
- Motion sensitivity

### ESP8266

```text
esp8266/esp8266.ino
```

You can customize the settings provided by the firmware.

### Flask Server

```text
Server/app.py
```

Contains the server-side logic and API handling.

### Dashboard

```text
Server/templates/index.html
```

Contains the web dashboard interface.

---

# 🧪 First Test

After completing the setup:

1. Start the Flask server.
2. Power the ESP32.
3. Power the ESP8266.
4. Wait for the sensors to connect.
5. Open the dashboard.
6. Allow calibration to complete.
7. Keep the environment still.
8. Move within the sensing area.
9. Observe the RSSI changes.
10. Observe the motion and presence values.

---

# 💡 Tips for Better Results

For more stable results:

- Keep the router in a fixed position.
- Keep both sensors stationary.
- Allow calibration to complete.
- Avoid unnecessary RF interference.
- Test in the same environment.
- Experiment with different sensor positions.
- Use controlled movement while testing.

---

# ❓ Troubleshooting

### Dashboard does not open

Check:

```text
✓ Flask server is running
✓ Correct server IP
✓ Port 5000
✓ Computer firewall
✓ Computer and sensors are on the same network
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
✓ Server IP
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
✓ Allow calibration to complete
✓ Keep sensors stationary
✓ Reduce RF interference
✓ Change sensor positions
✓ Test controlled movement
```

---

### Python server does not start

Check:

```text
✓ Python is installed
✓ requirements.txt was installed
✓ app.py is being run from the Server folder
✓ Port 5000 is available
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

Therefore, motion and presence results should be considered **experimental estimates**.

This project is intended for:

- 🎓 Education
- 🤖 Robotics
- 📡 RF experimentation
- 🌐 IoT
- 🔧 Electronics
- 🧪 Research
- 💻 Software development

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
- Signal Processing

---

# 📦 What's Included

The downloadable project contains:

```text
esp32/
esp8266/
Server/
README.md
LICENSE
.gitignore
```

The package includes the firmware, server, dashboard, and setup instructions required to build the project.

---

# ⭐ Support

If you find **WiFi Motion Sense** useful, consider giving the repository a ⭐ Star.

Your support helps **LifeTronix** continue creating projects in:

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

## 📡 WiFi Motion Sense

**RF Motion • Presence • Real-Time Monitoring**

Made with ❤️ by <strong>LifeTronix</strong>

</p>
