#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>

const char* ssid="your-wifi-name";
const char* password="your-password";
const char* serverURL="http://YOUR_SERVER_IP:5000/api/esp8266";

const char* SENSOR_ID="ESP8266_B";

const int SAMPLE_COUNT=60;
const int MEDIAN_WINDOW=5;

int samples[SAMPLE_COUNT];
int medianBuffer[MEDIAN_WINDOW];

int sampleIndex=0;
int medianIndex=0;
int totalSamples=0;

bool bufferFull=false;
bool medianFull=false;

unsigned long lastSend=0;
unsigned long lastWiFiCheck=0;

const unsigned long SEND_INTERVAL=300;
const unsigned long WIFI_CHECK_INTERVAL=5000;

float baseline=0;
float baselineVariance=0;
bool calibrated=false;

const int CALIBRATION_SAMPLES=80;
int calibrationCount=0;
float calibrationSum=0;
float calibrationSqSum=0;

float filteredRSSI=0;
float previousFilteredRSSI=0;

float motionEMA=0;
float deviationEMA=0;

const float EMA_ALPHA=0.25;
const float BASELINE_ALPHA=0.005;

float maxMotion=0;
float minMotion=999;

int motionEvents=0;
bool previousMotionState=false;


// ============================================
// MEDIAN FILTER
// ============================================

float sortAndMedian(int values[],int count){

  int temp[MEDIAN_WINDOW];

  for(int i=0;i<count;i++){
    temp[i]=values[i];
  }

  for(int i=0;i<count-1;i++){
    for(int j=i+1;j<count;j++){

      if(temp[j]<temp[i]){

        int swapValue=temp[i];
        temp[i]=temp[j];
        temp[j]=swapValue;

      }

    }
  }

  if(count%2==1){
    return temp[count/2];
  }

  return (temp[count/2-1]+temp[count/2])/2.0;

}


void addMedianSample(int rssi){

  medianBuffer[medianIndex]=rssi;

  medianIndex++;

  if(medianIndex>=MEDIAN_WINDOW){

    medianIndex=0;

    medianFull=true;

  }

}


float getMedianRSSI(){

  int count=medianFull?
    MEDIAN_WINDOW:
    medianIndex;

  if(count==0){
    return WiFi.RSSI();
  }

  return sortAndMedian(
    medianBuffer,
    count
  );

}


// ============================================
// SAMPLE BUFFER
// ============================================

void addSample(int value){

  samples[sampleIndex]=value;

  sampleIndex++;

  if(sampleIndex>=SAMPLE_COUNT){

    sampleIndex=0;

    bufferFull=true;

  }

  totalSamples++;

}


int getSampleCount(){

  return bufferFull?
    SAMPLE_COUNT:
    sampleIndex;

}


float calculateAverage(){

  int count=getSampleCount();

  if(count==0){
    return 0;
  }

  float sum=0;

  for(int i=0;i<count;i++){

    sum+=samples[i];

  }

  return sum/count;

}


float calculateVariance(float average){

  int count=getSampleCount();

  if(count<2){
    return 0;
  }

  float sum=0;

  for(int i=0;i<count;i++){

    float difference=
      samples[i]-average;

    sum+=
      difference*difference;

  }

  return sum/count;

}


float calculateStandardDeviation(
  float variance
){

  return sqrt(variance);

}


float constrainValue(
  float value,
  float minimum,
  float maximum
){

  if(value<minimum){
    return minimum;
  }

  if(value>maximum){
    return maximum;
  }

  return value;

}


// ============================================
// ROOM CALIBRATION
// ============================================

void performCalibration(float value){

  if(calibrated){
    return;
  }

  calibrationSum+=value;

  calibrationSqSum+=
    value*value;

  calibrationCount++;

  if(calibrationCount>=CALIBRATION_SAMPLES){

    baseline=
      calibrationSum/
      calibrationCount;

    float meanSquare=
      calibrationSqSum/
      calibrationCount;

    baselineVariance=
      meanSquare-
      (baseline*baseline);

    if(baselineVariance<0){

      baselineVariance=0;

    }

    calibrated=true;

    Serial.println();
    Serial.println(
      "================================"
    );

    Serial.println(
      "SENSOR B CALIBRATION COMPLETE"
    );

    Serial.print(
      "Baseline RSSI: "
    );

    Serial.println(
      baseline,
      2
    );

    Serial.print(
      "Baseline Noise: "
    );

    Serial.println(
      baselineVariance,
      3
    );

    Serial.println(
      "================================"
    );

  }

}


// ============================================
// ADAPTIVE BASELINE
// ============================================

void updateAdaptiveBaseline(
  float value,
  float motionScore
){

  if(!calibrated){
    return;
  }

  // Only slowly adapt when
  // the room is considered stable

  if(motionScore<0.08){

    baseline=

      baseline*
      (1.0-BASELINE_ALPHA)

      +

      value*
      BASELINE_ALPHA;

  }

}


// ============================================
// WIFI CONNECTION
// ============================================

void connectWiFi(){

  WiFi.mode(WIFI_STA);

  WiFi.begin(
    ssid,
    password
  );

  Serial.println();

  Serial.println(
    "========================================"
  );

  Serial.println(
    " WiFiSense V5"
  );

  Serial.println(
    " ESP8266 SENSOR B"
  );

  Serial.println(
    "========================================"
  );

  Serial.print(
    "Connecting to WiFi"
  );

  unsigned long startTime=
    millis();

  while(
    WiFi.status()!=WL_CONNECTED
  ){

    delay(500);

    Serial.print(".");

    if(
      millis()-startTime>20000
    ){

      Serial.println();

      Serial.println(
        "Connection timeout. Retrying..."
      );

      WiFi.disconnect();

      delay(1000);

      WiFi.begin(
        ssid,
        password
      );

      startTime=millis();

    }

  }

  Serial.println();

  Serial.println(
    "WiFi CONNECTED"
  );

  Serial.print(
    "IP: "
  );

  Serial.println(
    WiFi.localIP()
  );

  Serial.print(
    "RSSI: "
  );

  Serial.print(
    WiFi.RSSI()
  );

  Serial.println(
    " dBm"
  );

  Serial.println(
    "Starting room calibration..."
  );

  Serial.println(
    "Keep room still for about 25 seconds"
  );

}


// ============================================
// WIFI MONITOR
// ============================================

void checkWiFi(){

  if(
    millis()-lastWiFiCheck
    <
    WIFI_CHECK_INTERVAL
  ){
    return;
  }

  lastWiFiCheck=
    millis();

  if(
    WiFi.status()!=WL_CONNECTED
  ){

    Serial.println(
      "WiFi lost!"
    );

    WiFi.disconnect();

    delay(500);

    connectWiFi();

  }

}


// ============================================
// SEND SENSOR DATA
// ============================================

void sendData(){

  if(
    WiFi.status()!=WL_CONNECTED
  ){
    return;
  }

  int rawRSSI=
    WiFi.RSSI();


  // STEP 1
  // MEDIAN FILTER

  addMedianSample(
    rawRSSI
  );

  float medianRSSI=
    getMedianRSSI();


  // STEP 2
  // EXPONENTIAL FILTER

  if(totalSamples==0){

    filteredRSSI=
      medianRSSI;

  }else{

    filteredRSSI=

      EMA_ALPHA*
      medianRSSI

      +

      (1.0-EMA_ALPHA)*
      filteredRSSI;

  }


  // Add filtered data

  addSample(
    filteredRSSI
  );


  // Calibration

  performCalibration(
    filteredRSSI
  );


  // Statistics

  float average=
    calculateAverage();

  float variance=
    calculateVariance(
      average
    );

  float standardDeviation=
    calculateStandardDeviation(
      variance
    );


  // Baseline deviation

  float baselineDeviation=

    fabs(
      filteredRSSI-
      baseline
    );


  // Instant signal change

  float instantChange=

    fabs(
      filteredRSSI-
      previousFilteredRSSI
    );

  previousFilteredRSSI=
    filteredRSSI;


  // Smooth deviation

  deviationEMA=

    0.3*
    baselineDeviation

    +

    0.7*
    deviationEMA;


  // ========================================
  // LEVEL 5 MOTION ALGORITHM
  // ========================================

  float disturbanceScore=

    constrainValue(

      baselineDeviation/
      8.0,

      0,
      1

    );


  float varianceScore=

    constrainValue(

      standardDeviation/
      4.0,

      0,
      1

    );


  float instantScore=

    constrainValue(

      instantChange/
      4.0,

      0,
      1

    );


  float smoothScore=

    constrainValue(

      deviationEMA/
      6.0,

      0,
      1

    );


  // Weighted motion score

  float rawMotion=

    disturbanceScore*
    0.35

    +

    varianceScore*
    0.25

    +

    instantScore*
    0.20

    +

    smoothScore*
    0.20;


  // Motion smoothing

  motionEMA=

    motionEMA*
    0.65

    +

    rawMotion*
    0.35;


  float motion=

    constrainValue(

      motionEMA,

      0,
      1

    );


  // Adaptive threshold

  float threshold=
    0.10;

  if(
    baselineVariance>2
  ){

    threshold=
      0.15;

  }


  bool presence=

    calibrated

    &&

    motion>
    threshold;


  // ========================================
  // MOTION EVENT DETECTION
  // ========================================

  if(
    presence
    &&
    !previousMotionState
  ){

    motionEvents++;

  }


  previousMotionState=
    presence;


  // Maximum motion

  if(
    motion>
    maxMotion
  ){

    maxMotion=
      motion;

  }


  // Minimum motion

  if(
    motion<
    minMotion
  ){

    minMotion=
      motion;

  }


  // Slowly adapt baseline

  updateAdaptiveBaseline(

    filteredRSSI,

    motion

  );


  // ========================================
  // CREATE JSON
  // ========================================

  WiFiClient client;

  HTTPClient http;

  String json="{";


  json+="\"sensor\":\"";
  json+=SENSOR_ID;
  json+="\",";


  json+="\"rssi\":";
  json+=String(rawRSSI);
  json+=",";


  json+="\"filtered_rssi\":";
  json+=String(
    filteredRSSI,
    2
  );
  json+=",";


  json+="\"average\":";
  json+=String(
    average,
    2
  );
  json+=",";


  json+="\"baseline\":";
  json+=String(
    baseline,
    2
  );
  json+=",";


  json+="\"variance\":";
  json+=String(
    variance,
    3
  );
  json+=",";


  json+="\"stddev\":";
  json+=String(
    standardDeviation,
    3
  );
  json+=",";


  json+="\"deviation\":";
  json+=String(
    baselineDeviation,
    3
  );
  json+=",";


  json+="\"instant_change\":";
  json+=String(
    instantChange,
    3
  );
  json+=",";


  json+="\"motion\":";
  json+=String(
    motion,
    3
  );
  json+=",";


  json+="\"presence\":";

  json+=
    presence?
    "true":
    "false";

  json+=",";


  json+="\"calibrated\":";

  json+=
    calibrated?
    "true":
    "false";

  json+=",";


  json+="\"motion_events\":";
  json+=String(
    motionEvents
  );
  json+=",";


  json+="\"ip\":\"";

  json+=
    WiFi.localIP()
    .toString();

  json+="\"";


  json+="}";


  // ========================================
  // SEND TO FLASK
  // ========================================

  http.begin(
    client,
    serverURL
  );

  http.setTimeout(
    3000
  );

  http.addHeader(
    "Content-Type",
    "application/json"
  );

  int httpCode=
    http.POST(
      json
    );


  // ========================================
  // SERIAL MONITOR
  // ========================================

  Serial.println();

  Serial.println(
    "========== SENSOR B =========="
  );

  Serial.print(
    "Raw RSSI: "
  );

  Serial.println(
    rawRSSI
  );


  Serial.print(
    "Filtered: "
  );

  Serial.println(
    filteredRSSI,
    2
  );


  Serial.print(
    "Baseline: "
  );

  Serial.println(
    baseline,
    2
  );


  Serial.print(
    "Deviation: "
  );

  Serial.println(
    baselineDeviation,
    2
  );


  Serial.print(
    "Variance: "
  );

  Serial.println(
    variance,
    3
  );


  Serial.print(
    "Instant Change: "
  );

  Serial.println(
    instantChange,
    3
  );


  Serial.print(
    "Motion Score: "
  );

  Serial.println(
    motion,
    3
  );


  Serial.print(
    "Presence: "
  );

  Serial.println(
    presence?
    "YES":
    "NO"
  );


  Serial.print(
    "Calibration: "
  );

  Serial.println(
    calibrated?
    "READY":
    "CALIBRATING"
  );


  Serial.print(
    "Motion Events: "
  );

  Serial.println(
    motionEvents
  );


  Serial.print(
    "Server: "
  );

  Serial.println(
    httpCode
  );


  if(httpCode>0){

    Serial.println(
      http.getString()
    );

  }


  http.end();

}


// ============================================
// SETUP
// ============================================

void setup(){

  Serial.begin(
    115200
  );

  delay(
    1000
  );

  connectWiFi();

}


// ============================================
// MAIN LOOP
// ============================================

void loop(){

  checkWiFi();

  if(

    millis()-lastSend

    >=

    SEND_INTERVAL

  ){

    lastSend=
      millis();

    sendData();

  }

}
