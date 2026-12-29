# Plasma Stick 2040 W

Connect three 5 V WS2811 pixels to the `5V`, `DATA` (first DIN) and `GND` terminals with power disconnected. [main.py](../plasma-stick/main.py) drives GP15 in RGB order at 64/255 brightness.

## Install

1. Back up any files you need, especially `main.py`. Hold **BOOTSEL** while plugging in USB. Copy the [Pico W MicroPython UF2](https://micropython.org/download/RPI_PICO_W/) to `RPI-RP2`. Tested with v1.29.0. Skip this step if stock Pico W MicroPython is already installed.
2. Install [mpremote](https://docs.micropython.org/en/latest/reference/mpremote.html). Run `mpremote connect list` to find the Pico's serial port.
3. For Wi-Fi, fill in the same ignored `esp32-c6/src/secrets.h` as the [ESP32 example](esp32-c6.md#run-the-controller). The file is stored on the Pico. Skip the first copy for an offline chase on a fresh board.

From the repository root, replace `/dev/ttyACM3` with the Pico's port:

```sh
mpremote connect /dev/ttyACM3 fs cp esp32-c6/src/secrets.h :secrets.h
mpremote connect /dev/ttyACM3 fs cp plasma-stick/main.py :main.py
mpremote connect /dev/ttyACM3 reset
```

## Control

The Pico joins your 2.4 GHz network. Use a trusted network; the API has no login.

```sh
curl http://plasma-stick.local/api/state
curl -X PUT http://plasma-stick.local/api/state \
  -d 'effect=pulse' --data-urlencode 'color=#ff5500'
```

Set `ESP_URL=http://plasma-stick.local` in `web/.env.local`, then [start or restart the web controls](esp32-c6.md#run-the-web-controls). If the name does not resolve, use the IP printed on USB at startup. Remove the override to return to the ESP32.
