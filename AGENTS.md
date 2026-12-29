# Blinkenlichten

- This is a working example for people learning from the code. Keep changes small and docs short. Use simple technical English.
- Keep `blinkenlichten.ino` independent of the ESP32-C6 example in `esp32-c6/src/`. The Arduino IDE also compiles a root `src/` directory.
- Each board example must work without the other board's files. Keep the same HTTP API, non-blocking fades and offline chase.
- The optional web UI lives in `web/`. Use HTML and CSS first, then plain TypeScript. No UI frameworks. Send commands, not frames.
- Each example has its own `secrets.example.h`. Keep credentials in the ignored `secrets.h` beside it. Never print or commit them.
- Check firmware with `pio run` from the root. Check the UI with `npm ci` and `npm run build` in `web/`. Flash hardware only when asked.
- If the API changes, update the controls and curl examples in `docs/esp32-c6.md` and `docs/plasma-stick.md` together.
