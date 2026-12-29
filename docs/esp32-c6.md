# ESP32-C6 and four WS2811 LEDs

[FastLED](../esp32-c6/src/main.cpp) drives four RGB pixels on GPIO23 at brightness 64/255. The ESP32 runs the animation. Your computer serves the optional [web controls](../web/).

## Wire the LEDs

Disconnect power first. Check the labels on the strand, not just the wire colors.

| Strand | Connection |
| --- | --- |
| +5 V | Regulated 5 V supply |
| GND | Supply negative and ESP32 GND |
| First DIN | GPIO23 → 74AHCT125 → 330 Ω → DIN |

Power the ESP32 by USB. Four pixels can draw 240 mA at full white. Use the board's 5 V output only if rated for that load. Never connect an external supply's +5 V to USB power. Insulate the loose ends separately.

For 5 V data, power the 74AHCT125 at pin 14. Ground pins 1 and 7. Connect GPIO23 to pin 2 and pin 3 to the resistor near DIN. Add 100 nF between pins 14 and 7. Tie unused enables (4, 10, 13) high and inputs (5, 9, 12) low.

## Run the controller

For the offline chase, skip Wi-Fi setup. For web controls, copy the [template](../esp32-c6/src/secrets.example.h) once from the project root if `secrets.h` does not exist:

```sh
cp esp32-c6/src/secrets.example.h esp32-c6/src/secrets.h
```

Set `WIFI_SSID` and `WIFI_PASSWORD` in `secrets.h` for a 2.4 GHz network. Git ignores this file. Without an SSID the white chase runs offline. Only use the API on a trusted network; it has no login.

Build and upload with [PlatformIO](https://docs.platformio.org/en/latest/core/installation/index.html). Replace `/dev/ttyACM3` with your board's port.

```sh
pio device list
pio run -t upload --upload-port /dev/ttyACM3
pio device monitor -p /dev/ttyACM3 -b 115200
```

The default is the 8 MB DevKitC profile. For the 4 MB DevKitM add `-e esp32-c6-devkitm-1` to `pio run`. Press RESET with the monitor open to see the IP address.

## Run the web controls

Connect the board and computer to the same network. Install [Node.js LTS](https://nodejs.org/). From the project folder, run:

```sh
cd web
npm ci
npm run dev -- --host
```

Open the **Local** address in a browser on this computer, or the **Network** address on another device on the same network. You can edit the page without uploading new code to the board. In **Preview only**, changes stay in the browser. **Retry** reads the board's current settings.

Vite forwards `/api` to `http://blinkenlichten.local`. If that name does not resolve, put `CONTROLLER_URL=http://192.168.1.42` in `web/.env.local` using the board's IP. Restart Vite. Do not put Wi-Fi credentials in `web/`.

<img src="images/tablet-preview.png" alt="Web controls in preview mode with an amber pulse selected" width="350">

## HTTP API

```sh
curl http://blinkenlichten.local/api/state
curl -X PUT http://blinkenlichten.local/api/state \
  -d 'effect=pulse' --data-urlencode 'color=#ff5500'
```

`PUT` takes both form fields: `effect` (`chase`, `pulse`, `solid`, `off`) and `color` (`#RRGGBB`). Both calls return JSON, for example `{"effect":"pulse","color":"#ff5500"}`. Invalid settings return HTTP 400.

## Plan for 100 pixels

[PDF](wiring.pdf) · [SVG](wiring.svg) · [Graphviz source and render commands](wiring.dot)

![USB-powered ESP32-C6 and one 5 V power brick feeding two fused 50-pixel strands](wiring.png)

At full white, 100 pixels can draw 6 A. Use a regulated 5 V DC power brick such as the [Adafruit 658 (10 A)](https://www.digikey.de/de/products/detail/adafruit-industries-llc/658/5774322). Use a matching 5.5 × 2.1 mm barrel jack and wiring rated for 10 A up to the split. Check for 5 V DC with center positive and sleeve negative, then unplug the supply before wiring.

Power the ESP32 by USB and connect its GND, not its 5 V pin, to the supply. Use one fused branch per strand (3 A load each), not a breadboard. Feed both ends of each strand from its own branch. Connect only data and ground between pixels 50 and 51. Check wire ratings before increasing `kLedCount` to 100. Check the voltage at both strands under load.
