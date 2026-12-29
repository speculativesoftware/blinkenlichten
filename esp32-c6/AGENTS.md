# ESP32-C6

- Edit `src/main.cpp`. Keep the root Arduino Uno sketch separate.
- Defaults: four WS2811 pixels, RGB order, GPIO23, brightness 64/255.
- Keep `api.handleClient()` responsive during fades. Do not wait for Wi-Fi before starting the LEDs.
- Keep the two quoted strings in `src/secrets.example.h` compatible with the Plasma Stick parser. Never print or commit `src/secrets.h`.
- Run `pio run` from the repository root. Use `pio run -e esp32-c6-devkitm-1` for the 4 MB board. Upload only when asked.
- After an upload, check `GET` and `PUT /api/state` using `docs/esp32-c6.md`. Keep the tablet controls compatible with both boards.
