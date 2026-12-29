# Plasma Stick 2040 W

For the offline animation you only need [main.py](../plasma-stick/main.py) and a Pico W running MicroPython.

## Wire and run

1. Disconnect power. Connect three 5 V WS2811 LEDs to `5V`, `DATA` (first LED’s `DIN`) and `GND`. The board uses GP15 for data.
2. Back up any files you need, especially `main.py`. If MicroPython is not installed, hold **BOOTSEL** while plugging in USB. Copy the [Pico W MicroPython UF2](https://micropython.org/download/RPI_PICO_W/) to `RPI-RP2`.
3. Install [mpremote](https://docs.micropython.org/en/latest/reference/mpremote.html). Run `mpremote connect list` to find the Pico’s port.

Open a terminal in `plasma-stick/`. Replace `/dev/ttyACM3` with your port:

```sh
mpremote connect /dev/ttyACM3 fs cp main.py :main.py
mpremote connect /dev/ttyACM3 reset
```

The three LEDs should fade in and out one at a time. For two 50-pixel strands, use the [100-pixel wiring plan](#plan-for-100-pixels) instead.

## Optional Wi-Fi

In `plasma-stick/`, copy [secrets.example.h](../plasma-stick/secrets.example.h) to `secrets.h` once. Edit only the quoted Wi-Fi name and password in `secrets.h`. Git ignores this file.

```sh
mpremote connect /dev/ttyACM3 fs cp secrets.h :secrets.h
mpremote connect /dev/ttyACM3 reset
```

The Pico stores the file and joins your 2.4 GHz network. Use a trusted network; the API has no login.

## HTTP API

```sh
curl http://plasma-stick.local/api/state
curl -X PUT http://plasma-stick.local/api/state \
  -d 'effect=pulse' --data-urlencode 'color=#ff5500'
```

`PUT` takes `effect` (`chase`, `pulse`, `solid`, `off`) and `color` (`#RRGGBB`). Both calls return the effect, color and LED count as JSON.

## Optional web controls

Set `CONTROLLER_URL=http://plasma-stick.local` in `web/.env.local`, then [start or restart the web controls](../README.md#web-controls-optional). If the name does not resolve, use the IP printed on USB at startup.

## Plan for 100 pixels

[PDF (A4)](plasma-stick-wiring.pdf) · [SVG](plasma-stick-wiring.svg) · [Graphviz source and render commands](plasma-stick-wiring.dot)

![USB-powered Plasma Stick and one 5 V power brick feeding two fused 50-pixel strands](plasma-stick-wiring.png)

Use **5 V pixels**. At 60 mA per pixel, 100 pixels draw about 6 A (30 W) at full white. Use a regulated 5 V DC power brick such as the [Adafruit 658 (10 A)](https://www.digikey.de/de/products/detail/adafruit-industries-llc/658/5774322).

1. Use a matching 5.5 × 2.1 mm barrel jack and wiring rated for 10 A up to the split. Check for 5 V DC with center positive and sleeve negative, then unplug the supply before wiring.
2. Power the Stick by USB. Connect only `DATA` and `GND`. **Leave `5V` disconnected**: it connects directly to USB power on the [board schematic](https://cdn.shopify.com/s/files/1/0174/1800/files/plasma_stick_schematic.pdf?v=1667910096).
3. Feed both ends of each strand from its own fused branch (3 A load each). Use the jack’s sleeve for the common ground. Connect only data and ground between pixels 50 and 51.
4. Set `LED_COUNT = 100` in `main.py` and upload it. Check the voltage at each strand under load.
