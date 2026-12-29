"""Plasma Stick 2040 W: three WS2811 RGB pixels and a local HTTP API."""

import asyncio
import json
import network
import time
from machine import Pin, bitstream

DATA = Pin(15, Pin.OUT, value=0)
LED_COUNT = 3
BRIGHTNESS = 64  # 0–255
pixels = bytearray(3 * LED_COUNT)
state = {"effect": "chase", "color": "#ffffff", "ledCount": LED_COUNT}
rgb = (255, 255, 255)
started = time.ticks_ms()


async def animate():
    while True:
        effect = state["effect"]
        frame = time.ticks_diff(time.ticks_ms(), started) // 10
        step = frame % 510
        level = 255 if effect == "solid" else min(step, 510 - step)
        active = (frame // 510) % LED_COUNT
        for i in range(LED_COUNT):
            lit = effect != "off" and (effect != "chase" or i == active)
            for channel in range(3):
                pixels[3 * i + channel] = rgb[channel] * level * BRIGHTNESS // 65025 if lit else 0
        # 800 kHz, RGB byte order. Timing is in nanoseconds (0 high/low, 1 high/low).
        bitstream(DATA, 0, (375, 875, 750, 500), pixels)
        await asyncio.sleep_ms(10)


def set_state(body):
    global rgb, started
    fields = dict(pair.split("=", 1) for pair in body.decode().split("&"))
    effect = fields.get("effect")
    color = fields.get("color", "").replace("%23", "#").lower()
    if effect not in ("chase", "pulse", "solid", "off"):
        raise ValueError
    if len(color) != 7 or color[0] != "#" or any(c not in "0123456789abcdef" for c in color[1:]):
        raise ValueError
    if effect != state["effect"]:
        started = time.ticks_ms()
    rgb = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))
    state["effect"] = effect
    state["color"] = color


async def request(reader):
    method, path, _ = (await reader.readline()).split()
    length = 0
    while True:
        line = await reader.readline()
        if line == b"\r\n":
            break
        if not line:
            raise ValueError
        if line.lower().startswith(b"content-length:"):
            length = int(line.split(b":", 1)[1].strip())
    if path != b"/api/state":
        return "404 Not Found"
    if method == b"PUT":
        if not 0 < length <= 128:
            raise ValueError
        set_state(await reader.readexactly(length))
    elif method != b"GET":
        return "405 Method Not Allowed"
    return "200 OK"


async def handle(reader, writer):
    try:
        try:
            status = await asyncio.wait_for_ms(request(reader), 3000)
        except (ValueError, EOFError, asyncio.TimeoutError):
            status = "400 Bad Request"
        body = json.dumps(state if status == "200 OK" else {"error": status})
        writer.write(("HTTP/1.1 %s\r\nContent-Type: application/json\r\n"
                      "Content-Length: %d\r\nCache-Control: no-store\r\n"
                      "Connection: close\r\n\r\n%s" % (status, len(body), body)).encode())
        await writer.drain()
    except OSError:
        pass  # The client disconnected.
    finally:
        writer.close()
        await writer.wait_closed()


def wifi_settings():
    # Read the same two quoted strings as the ESP32, without executing the file.
    settings = {}
    try:
        with open("secrets.h") as source:
            for line in source:
                if line.startswith("constexpr char WIFI_"):
                    name, value = line.split("=", 1)
                    settings[name.split()[2][:-2]] = json.loads(value.strip().rstrip(";"))
    except (OSError, ValueError):
        return "", ""
    return settings.get("WIFI_SSID", ""), settings.get("WIFI_PASSWORD", "")


async def main():
    ssid, password = wifi_settings()
    if not ssid:
        print("Offline: copy secrets.h to the Pico to enable Wi-Fi")
        await animate()
        return

    asyncio.create_task(animate())
    network.hostname("plasma-stick")
    wifi = network.WLAN(network.STA_IF)
    wifi.active(True)
    wifi.connect(ssid, password)
    while not wifi.isconnected():
        await asyncio.sleep_ms(500)
    print("API: http://%s/api/state" % wifi.ifconfig()[0])
    server = await asyncio.start_server(handle, "0.0.0.0", 80)
    await server.wait_closed()


asyncio.run(main())
