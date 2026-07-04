#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include <WiFi.h>
#include <WiFiUdp.h>

#define Trigger 5
#define Echo 18
#define motor1 17
#define motor2 16
#define SOUND_SPEED 0.034

const int freq = 5000;
const int resolution = 8;
const char* ssid = "Shivam";
const char* password = "12345678";
const char* ros2_ip = "10.159.9.88";
const int udp_port = 5005;
const unsigned int localPort = 5008;

uint8_t packetBuffer; 
QueueHandle_t sensorQueue;

void Taskone(void *pvParameters);
void Tasktwo(void *pvParameters);

// A single UDP instance can handle both reading and writing safely
WiFiUDP udp;

void setup(){
  Serial.begin(115200);
  pinMode(Trigger, OUTPUT);
  pinMode(Echo, INPUT);
  
  ledcAttach(motor1, freq, resolution);
  ledcAttach(motor2, freq, resolution);
  
  sensorQueue = xQueueCreate(1, sizeof(float));
  
  WiFi.begin(ssid, password);
  while(WiFi.status() != WL_CONNECTED){
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi Connected!");

  // Start listening on the local port
  udp.begin(localPort);

  xTaskCreatePinnedToCore(
    Taskone,
    "Sensor",
    3072, // Increased stack size slightly for safe network operations
    NULL,
    1,
    NULL,
    0
  );

  xTaskCreatePinnedToCore(
    Tasktwo,
    "motor",
    3072, // Increased stack size slightly for safe network operations
    NULL,
    1,
    NULL,
    1
  );
}

void loop(){
  // Deletes the setup/loop task to free memory
  vTaskDelete(NULL);
}

void Taskone(void *pvParameters){
  (void) pvParameters;
  long duration;
  float distance;

  for(;;){
    // Clean low pulse
    digitalWrite(Trigger, LOW);
    delayMicroseconds(2);
    
    // Exact 10 microsecond high pulse required by HC-SR04
    digitalWrite(Trigger, HIGH);
    delayMicroseconds(10); 
    digitalWrite(Trigger, LOW);
    
    // Measure returning pulse duration
    duration = pulseIn(Echo, HIGH, 30000); // 30ms timeout prevents freezing if no obstacle
    distance = duration * SOUND_SPEED / 2;
    
    // Update local queue
    xQueueOverwrite(sensorQueue, &distance);

    // Send data to ROS 2
    udp.beginPacket(ros2_ip, udp_port);
    udp.write((uint8_t*)(&distance), sizeof(distance));
    udp.endPacket();

    // Stream sensor data to ROS 2 at roughly 10Hz (every 100ms)
    vTaskDelay(pdMS_TO_TICKS(100));
  }
}

void Tasktwo(void *pvParameters){
  (void) pvParameters;
  for(;;){
    int packetsize = udp.parsePacket();
    if(packetsize > 0){
      udp.read(&packetBuffer, 1);
      uint8_t sharedPwmValue = packetBuffer;

      ledcWrite(motor1, sharedPwmValue);
      ledcWrite(motor2, sharedPwmValue);

      Serial.print("Applied Shared PWM: ");
      Serial.println(sharedPwmValue);
    }
    
    // CRITICAL: Feeds the Watchdog Timer and prevents Core 1 crashes
    // Checks for incoming UDP configurations every 5ms
    vTaskDelay(pdMS_TO_TICKS(5));
  }
}
