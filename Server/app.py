from flask import Flask, render_template, jsonify, request
import time
from collections import deque
from threading import Lock

app = Flask(__name__)

# ============================================
# CONFIGURATION
# ============================================

SENSOR_TIMEOUT = 5.0

ROOM_WIDTH = 8.0
ROOM_HEIGHT = 6.0

# Approximate sensor positions in virtual room
SENSOR_A_X = 1.0
SENSOR_A_Y = 3.0

SENSOR_B_X = 7.0
SENSOR_B_Y = 3.0

HISTORY_SIZE = 120

# Smoothing values
POSITION_SMOOTHING = 0.18
MOTION_SMOOTHING = 0.25
CONFIDENCE_SMOOTHING = 0.20

lock = Lock()


# ============================================
# SENSOR DATA FACTORY
# ============================================

def create_sensor_data(name):

    return {
        "name": name,

        "connected": False,

        "rssi": 0,
        "filtered_rssi": 0,
        "average": 0,
        "baseline": 0,

        "variance": 0,
        "stddev": 0,

        "deviation": 0,
        "instant_change": 0,

        "motion": 0,
        "presence": False,

        "calibrated": False,

        "motion_events": 0,

        "ip": "Waiting...",

        "last_seen": 0
    }


# ============================================
# MAIN SYSTEM STATE
# ============================================

sensor_a = create_sensor_data("ESP32_A")
sensor_b = create_sensor_data("ESP8266_B")

system_state = {

    "motion": 0.0,

    "presence": False,

    "confidence": 0.0,

    "direction": "WAITING",

    "position_x": ROOM_WIDTH / 2,
    "position_y": ROOM_HEIGHT / 2,

    "raw_position_x": ROOM_WIDTH / 2,
    "raw_position_y": ROOM_HEIGHT / 2,

    "movement_events": 0,

    "last_motion_state": False,

    "last_update": 0
}


# ============================================
# HISTORY BUFFERS
# ============================================

history = deque(maxlen=HISTORY_SIZE)


# ============================================
# HELPER FUNCTIONS
# ============================================

def clamp(value, minimum, maximum):

    if value < minimum:
        return minimum

    if value > maximum:
        return maximum

    return value


def lerp(current, target, amount):

    return current + (target - current) * amount


def sensor_online(sensor):

    return (
        time.time() - sensor["last_seen"]
        < SENSOR_TIMEOUT
    )


def calculate_sensor_quality(sensor):

    if not sensor_online(sensor):
        return 0.0

    if not sensor["calibrated"]:
        return 0.2

    quality = 1.0

    # Very unstable baseline reduces confidence
    variance = float(
        sensor.get("variance", 0)
    )

    if variance > 10:
        quality *= 0.4

    elif variance > 5:
        quality *= 0.7

    elif variance > 3:
        quality *= 0.85

    return clamp(quality, 0.0, 1.0)


# ============================================
# SENSOR FUSION
# ============================================

def process_sensor_fusion():

    global system_state

    a_online = sensor_online(sensor_a)
    b_online = sensor_online(sensor_b)

    sensor_a["connected"] = a_online
    sensor_b["connected"] = b_online

    motion_a = float(
        sensor_a["motion"]
    ) if a_online else 0.0

    motion_b = float(
        sensor_b["motion"]
    ) if b_online else 0.0

    quality_a = calculate_sensor_quality(
        sensor_a
    )

    quality_b = calculate_sensor_quality(
        sensor_b
    )

    calibrated_a = (
        sensor_a["calibrated"]
        and a_online
    )

    calibrated_b = (
        sensor_b["calibrated"]
        and b_online
    )

    # ========================================
    # COMBINED MOTION
    # ========================================

    if a_online and b_online:

        weighted_motion = (

            motion_a * quality_a +

            motion_b * quality_b

        ) / max(
            quality_a + quality_b,
            0.001
        )

    elif a_online:

        weighted_motion = motion_a

    elif b_online:

        weighted_motion = motion_b

    else:

        weighted_motion = 0.0


    # Extra bonus when BOTH sensors detect movement
    if motion_a > 0.12 and motion_b > 0.12:

        weighted_motion += 0.08


    weighted_motion = clamp(
        weighted_motion,
        0.0,
        1.0
    )


    # Smooth combined motion
    system_state["motion"] = lerp(

        system_state["motion"],

        weighted_motion,

        MOTION_SMOOTHING

    )


    # ========================================
    # PRESENCE DETECTION
    # ========================================

    presence_threshold = 0.12

    if calibrated_a and calibrated_b:

        presence_threshold = 0.10

    elif calibrated_a or calibrated_b:

        presence_threshold = 0.13

    else:

        presence_threshold = 0.20


    raw_presence = (

        system_state["motion"]

        > presence_threshold

    )


    # ========================================
    # MOVEMENT EVENT COUNT
    # ========================================

    if (

        raw_presence

        and

        not system_state["last_motion_state"]

    ):

        system_state["movement_events"] += 1


    system_state["last_motion_state"] = (
        raw_presence
    )

    system_state["presence"] = (
        raw_presence
    )


    # ========================================
    # DIRECTION DETECTION
    # ========================================

    difference = motion_a - motion_b

    direction_threshold = 0.08


    if not a_online and not b_online:

        direction = "OFFLINE"

    elif not calibrated_a and not calibrated_b:

        direction = "CALIBRATING"

    elif not raw_presence:

        direction = "STABLE"

    elif difference > direction_threshold:

        direction = "TOWARD SENSOR A"

    elif difference < -direction_threshold:

        direction = "TOWARD SENSOR B"

    else:

        direction = "BETWEEN SENSORS"


    system_state["direction"] = direction


    # ========================================
    # APPROXIMATE POSITION ESTIMATION
    # ========================================

    total_motion = motion_a + motion_b


    if total_motion > 0.001:

        # More disturbance near A -> position closer to A
        weight_a = motion_a / total_motion

        weight_b = motion_b / total_motion

        raw_x = (

            SENSOR_A_X * weight_a

            +

            SENSOR_B_X * weight_b

        )

    else:

        raw_x = ROOM_WIDTH / 2


    # Estimate Y using overall signal disturbance.
    # This is intentionally approximate, not physical ranging.
    if raw_presence:

        raw_y = (

            ROOM_HEIGHT / 2

            +

            (motion_a + motion_b - 0.5)

            * 1.5

        )

    else:

        raw_y = ROOM_HEIGHT / 2


    raw_x = clamp(
        raw_x,
        0.0,
        ROOM_WIDTH
    )

    raw_y = clamp(
        raw_y,
        0.0,
        ROOM_HEIGHT
    )


    system_state["raw_position_x"] = raw_x

    system_state["raw_position_y"] = raw_y


    # Smooth position
    system_state["position_x"] = lerp(

        system_state["position_x"],

        raw_x,

        POSITION_SMOOTHING

    )


    system_state["position_y"] = lerp(

        system_state["position_y"],

        raw_y,

        POSITION_SMOOTHING

    )


    # ========================================
    # CONFIDENCE
    # ========================================

    confidence = 0.0

    if a_online:

        confidence += 0.35 * quality_a

    if b_online:

        confidence += 0.35 * quality_b


    # Both sensors provide agreement bonus
    if a_online and b_online:

        confidence += 0.20


    # Both calibrated bonus
    if calibrated_a and calibrated_b:

        confidence += 0.10


    confidence = clamp(
        confidence,
        0.0,
        1.0
    )


    system_state["confidence"] = lerp(

        system_state["confidence"],

        confidence,

        CONFIDENCE_SMOOTHING

    )


    # ========================================
    # SAVE HISTORY
    # ========================================

    history.append({

        "time": round(time.time(), 2),

        "motion_a": round(motion_a, 3),

        "motion_b": round(motion_b, 3),

        "combined_motion": round(
            system_state["motion"],
            3
        ),

        "presence": raw_presence,

        "x": round(
            system_state["position_x"],
            2
        ),

        "y": round(
            system_state["position_y"],
            2
        )

    })


    system_state["last_update"] = (
        time.time()
    )


# ============================================
# UPDATE SENSOR DATA
# ============================================

def update_sensor(sensor, incoming):

    sensor["rssi"] = incoming.get(
        "rssi",
        sensor["rssi"]
    )

    sensor["filtered_rssi"] = incoming.get(
        "filtered_rssi",
        sensor["filtered_rssi"]
    )

    sensor["average"] = incoming.get(
        "average",
        sensor["average"]
    )

    sensor["baseline"] = incoming.get(
        "baseline",
        sensor["baseline"]
    )

    sensor["variance"] = incoming.get(
        "variance",
        sensor["variance"]
    )

    sensor["stddev"] = incoming.get(
        "stddev",
        sensor["stddev"]
    )

    sensor["deviation"] = incoming.get(
        "deviation",
        sensor["deviation"]
    )

    sensor["instant_change"] = incoming.get(
        "instant_change",
        sensor["instant_change"]
    )

    sensor["motion"] = clamp(
        float(
            incoming.get(
                "motion",
                sensor["motion"]
            )
        ),
        0.0,
        1.0
    )

    sensor["presence"] = bool(
        incoming.get(
            "presence",
            False
        )
    )

    sensor["calibrated"] = bool(
        incoming.get(
            "calibrated",
            False
        )
    )

    sensor["motion_events"] = int(
        incoming.get(
            "motion_events",
            sensor["motion_events"]
        )
    )

    sensor["ip"] = incoming.get(
        "ip",
        sensor["ip"]
    )

    sensor["last_seen"] = time.time()

    sensor["connected"] = True


# ============================================
# HOME PAGE
# ============================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ============================================
# ESP32 SENSOR A
# ============================================

@app.route(
    "/api/esp",
    methods=["POST"]
)
def receive_esp32():

    incoming = request.get_json(
        silent=True
    )

    if not incoming:

        return jsonify({
            "status": "error",
            "message": "No JSON received"
        }), 400


    with lock:

        update_sensor(
            sensor_a,
            incoming
        )

        process_sensor_fusion()


    print(
        "[ESP32 A] "
        f"RSSI={sensor_a['rssi']} "
        f"Motion={sensor_a['motion']:.3f} "
        f"Presence={sensor_a['presence']}"
    )


    return jsonify({

        "status": "ok",

        "sensor": "ESP32_A",

        "server_time": time.time()

    })


# ============================================
# ESP8266 SENSOR B
# ============================================

@app.route(
    "/api/esp8266",
    methods=["POST"]
)
def receive_esp8266():

    incoming = request.get_json(
        silent=True
    )

    if not incoming:

        return jsonify({
            "status": "error",
            "message": "No JSON received"
        }), 400


    with lock:

        update_sensor(
            sensor_b,
            incoming
        )

        process_sensor_fusion()


    print(
        "[ESP8266 B] "
        f"RSSI={sensor_b['rssi']} "
        f"Motion={sensor_b['motion']:.3f} "
        f"Presence={sensor_b['presence']}"
    )


    return jsonify({

        "status": "ok",

        "sensor": "ESP8266_B",

        "server_time": time.time()

    })


# ============================================
# DASHBOARD DATA
# ============================================

@app.route("/api/data")
def get_data():

    with lock:

        process_sensor_fusion()

        return jsonify({

            "system": {

                "connected_a":
                    sensor_online(sensor_a),

                "connected_b":
                    sensor_online(sensor_b),

                "presence":
                    system_state["presence"],

                "motion":
                    round(
                        system_state["motion"],
                        3
                    ),

                "confidence":
                    round(
                        system_state["confidence"] * 100,
                        1
                    ),

                "direction":
                    system_state["direction"],

                "x":
                    round(
                        system_state["position_x"],
                        2
                    ),

                "y":
                    round(
                        system_state["position_y"],
                        2
                    ),

                "movement_events":
                    system_state[
                        "movement_events"
                    ]

            },

            "sensor_a": {

                "name":
                    sensor_a["name"],

                "connected":
                    sensor_online(sensor_a),

                "rssi":
                    sensor_a["rssi"],

                "filtered_rssi":
                    sensor_a[
                        "filtered_rssi"
                    ],

                "baseline":
                    sensor_a["baseline"],

                "variance":
                    sensor_a["variance"],

                "deviation":
                    sensor_a["deviation"],

                "motion":
                    round(
                        sensor_a["motion"],
                        3
                    ),

                "presence":
                    sensor_a["presence"],

                "calibrated":
                    sensor_a["calibrated"],

                "motion_events":
                    sensor_a[
                        "motion_events"
                    ],

                "ip":
                    sensor_a["ip"]

            },

            "sensor_b": {

                "name":
                    sensor_b["name"],

                "connected":
                    sensor_online(sensor_b),

                "rssi":
                    sensor_b["rssi"],

                "filtered_rssi":
                    sensor_b[
                        "filtered_rssi"
                    ],

                "baseline":
                    sensor_b["baseline"],

                "variance":
                    sensor_b["variance"],

                "deviation":
                    sensor_b["deviation"],

                "motion":
                    round(
                        sensor_b["motion"],
                        3
                    ),

                "presence":
                    sensor_b["presence"],

                "calibrated":
                    sensor_b["calibrated"],

                "motion_events":
                    sensor_b[
                        "motion_events"
                    ],

                "ip":
                    sensor_b["ip"]

            },

            "history":
                list(history)[-40:]

        })


# ============================================
# SYSTEM STATUS
# ============================================

@app.route("/api/status")
def status():

    return jsonify({

        "server":
            "online",

        "sensor_a":
            sensor_online(sensor_a),

        "sensor_b":
            sensor_online(sensor_b),

        "history_size":
            len(history),

        "uptime":
            round(
                time.time() -
                app_start_time,
                1
            )

    })


# ============================================
# START SERVER
# ============================================

if __name__ == "__main__":

    app_start_time = time.time()

    print()
    print("==========================================")
    print("        WiFiSense V5 SERVER")
    print("==========================================")
    print()
    print("Dual Sensor Fusion Enabled")
    print()
    print("Sensor A: ESP32")
    print("Sensor B: ESP8266")
    print()
    print("Server URLs:")
    print("http://192.168.137.1:5000")
    print("http://localhost:5000")
    print()
    print("Waiting for sensors...")
    print("==========================================")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        threaded=True
    )
