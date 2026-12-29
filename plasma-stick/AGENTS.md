# Plasma Stick 2040 W

- Edit `main.py` for stock Pico W MicroPython. Use built-in modules, not PlatformIO.
- Defaults: three WS2811 pixels, RGB order, GP15, brightness 64/255.
- Use `asyncio` so the LEDs keep running while Wi-Fi connects. Keep the offline chase.
- This example must work from this folder alone. Wi-Fi is optional. Use the local `secrets.example.h` template and upload `secrets.h` alongside `main.py`. Never print or commit credentials.
- Follow `docs/plasma-stick.md`. Confirm the Pico port with `mpremote connect list`. Back up the existing `main.py` before replacing it. Upload only when asked.
- Check `GET` and `PUT /api/state` at `plasma-stick.local`. Keep `ledCount` in the response so the web preview shows three pixels.
