#include <Arduino.h>
#include <FastLED.h>
#include <WiFi.h>
#include <ESPmDNS.h>
#include <WebServer.h>

#if __has_include("secrets.h")
#include "secrets.h"
#else
#include "secrets.example.h"
#endif

constexpr uint8_t kDataPin = 23;
constexpr int kLedCount = 4;
constexpr uint8_t kBrightness = 64;
constexpr uint16_t kStepMs = 10;
CRGB leds[kLedCount];

WebServer api(80);
String effect = "chase";
uint32_t color = 0xffffff;
uint32_t startedAt = 0;

void sendState() {
    char json[64];
    snprintf(json, sizeof(json), "{\"effect\":\"%s\",\"color\":\"#%06lx\"}",
             effect.c_str(), static_cast<unsigned long>(color));
    api.sendHeader("Cache-Control", "no-store");
    api.send(200, "application/json", json);
}

void setState() {
    const String next = api.arg("effect");
    const String hex = api.arg("color");
    if (next != "chase" && next != "pulse" && next != "solid" && next != "off") {
        api.send(400, "text/plain", "Expected chase, pulse, solid or off");
        return;
    }
    if (hex.length() != 7 || hex[0] != '#' || strspn(hex.c_str() + 1, "0123456789abcdefABCDEF") != 6) {
        api.send(400, "text/plain", "Expected #RRGGBB");
        return;
    }
    if (effect != next) startedAt = millis();
    effect = next;
    color = strtoul(hex.c_str() + 1, nullptr, 16);
    sendState();
}

// Draw one frame at a time so an HTTP request can interrupt a fade.
void drawFrame() {
    const uint32_t frame = (millis() - startedAt) / kStepMs;
    const int step = frame % 510;
    CRGB pixel(color);
    if (effect == "chase" || effect == "pulse") {
        pixel.nscale8(step <= 255 ? step : 510 - step);
    }
    FastLED.clear();
    if (effect == "chase") {
        leds[(frame / 510) % kLedCount] = pixel;
    } else if (effect != "off") {
        fill_solid(leds, kLedCount, pixel);
    }
    FastLED.show();
}

void setup() {
    Serial.begin(115200);
    FastLED.addLeds<WS2811, kDataPin, RGB>(leds, kLedCount);
    FastLED.setBrightness(kBrightness);
    FastLED.clear(true);

    if (!WIFI_SSID[0]) {
        Serial.println("Offline: set Wi-Fi in secrets.h to enable the API");
        return;
    }
    api.on("/api/state", HTTP_GET, sendState);
    api.on("/api/state", HTTP_PUT, setState);
    WiFi.persistent(false);
    WiFi.mode(WIFI_STA);
    WiFi.setAutoReconnect(true);
    WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
}

void loop() {
    static bool online = false;
    if (WIFI_SSID[0] && WiFi.status() == WL_CONNECTED) {
        if (!online) {
            api.begin();
            MDNS.begin("blinkenlichten");
            Serial.printf("API: http://%s/api/state\n", WiFi.localIP().toString().c_str());
            online = true;
        }
        api.handleClient();
    } else if (online) {
        api.stop();
        MDNS.end();
        online = false;
    }

    EVERY_N_MILLISECONDS(kStepMs) { drawFrame(); }
    delay(1);
}
