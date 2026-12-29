# Blinkenlichten

- This is a working example for people learning from the code. Keep changes small and docs short. Use simple technical English.
- Keep `blinkenlichten.ino` independent of the ESP32-C6 example in `esp32-c6/src/`. The Arduino IDE also compiles a root `src/` directory.
- The ESP32 and Plasma Stick (`plasma-stick/main.py`) run the same LED controls and HTTP API. Keep fades non-blocking and the offline examples working.
- The tablet UI lives in `web/`. Use HTML and CSS first, then plain TypeScript. No UI frameworks. Send commands, not frames.
- Keep Wi-Fi credentials in the ignored `secrets.h`. Never print or commit them. Only edit `secrets.example.h` for shared defaults.
- Check firmware with `pio run` from the root. Check the UI with `npm ci` and `npm run build` in `web/`. Flash hardware only when asked.
- If the API changes, update the controls and curl examples in `docs/esp32-c6.md` and `docs/plasma-stick.md` together.
