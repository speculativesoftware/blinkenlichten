# blinkenlichten @fhp

![](./docs/images/blinkenlichten.gif)

- [blinkenlichten @fhp](#blinkenlichten-fhp)
  - [ESP32-C6 experiment (PlatformIO)](#esp32-c6-experiment-platformio)
  - [Plasma Stick 2040 W (MicroPython)](#plasma-stick-2040-w-micropython)
  - [Tablet controls](#tablet-controls)
  - [FastLED Starter](#fastled-starter)
    - [Gotchas to know about LEDs and FastLED](#gotchas-to-know-about-leds-and-fastled)
      - [RGB vs HSV](#rgb-vs-hsv)
      - [Common Ground](#common-ground)
      - [Power Supply](#power-supply)

## ESP32-C6 experiment (PlatformIO)

[C++ and FastLED](esp32-c6/src/main.cpp) drive four WS2811 LEDs on **GPIO23**. Run `pio run` from the repository root to build the 8 MB version.

[Wiring and upload](docs/esp32-c6.md) · `http://blinkenlichten.local/api/state`

## Plasma Stick 2040 W (MicroPython)

[MicroPython](plasma-stick/main.py) drives three WS2811 LEDs on **GP15**. Connect DIN to `DATA`. Copy `main.py` to the Pico W with `mpremote` and reset the board.

[Wiring and installation](docs/plasma-stick.md) · `http://plasma-stick.local/api/state`

## Tablet controls

Both boards run the animation locally. Without Wi-Fi, the LEDs fade one at a time.

1. If `esp32-c6/src/secrets.h` is missing, copy [secrets.example.h](esp32-c6/src/secrets.example.h) to that path. Set your 2.4 GHz Wi-Fi credentials in `secrets.h`. Git ignores it.
2. Upload using the board guide above. Use the same trusted network for the board, computer and tablet. The API has no login.
3. For the Plasma Stick, set `ESP_URL=http://plasma-stick.local` in `web/.env.local`. Remove this line for the ESP32.
4. Start [Vite](web/) on the computer and open its **Network** URL on the tablet.

```sh
cd web
npm ci
npm run dev -- --host
```

Choose **Chase**, **Pulse**, **Solid** or **Off** and a color. Edit the controls without reflashing the board. [HTTP examples](docs/esp32-c6.md#http-api)

## FastLED Starter

[Arduino Uno R4 sketch](blinkenlichten.ino) · Use the Arduino IDE for this version, not the PlatformIO configuration above.

Starter sketch to get up and running with the [FastLED](https://github.com/FastLED/FastLED) library and the LEDs we have currently at @hbk-bs (WS2811 Color Order RGB).

> [!IMPORTANT]
>
> - Make sure to install the FastLED library in the Arduino IDE.
> - Make sure to install the Board definition for the Arduino Uno R4 in the Arduino IDE.
> - Make sure to adjust the `NUM_LEDS` to the number of LEDs you are using.
> - Make sure to adjust the `LED_PIN` to the pin you are using.

![](./docs/images/fastled_starter_bb.png)

### Gotchas to know about LEDs and FastLED

#### RGB vs HSV

Even when it has HSV built in it uses a range of 0 to 255 for all the values rather then 360, 100, 100 what we are used from using p5.js or Processing. Here are two sketches (p5.js and Processing) to convert these colors.

```js
let h = 330;
let s = 80;
let b = 80;

function setup() {
	createCanvas(400, 400);
	colorMode(HSB, 360, 100, 100);
	let c = color(h, s, b);

	background(c);
	fill(0); // black text
	text(`H: ${floor(map(h, 0, 360, 0, 255))}`, 10, 10);
	text(`S: ${floor(map(s, 0, 360, 0, 255))}`, 10, 30);
	text(`B: ${floor(map(b, 0, 360, 0, 255))}`, 10, 50);
}
```

Same thing for Processing.

```java
float h = 330;
float s = 80;
float b = 80;
colorMode(HSB, 360, 100, 100);
color c = color(h,s,b);

background(c);
text("H: "+floor( map(h, 0, 360, 0, 255)), 10, 20);
text("S: "+floor( map(s, 0, 360, 0, 255)), 10, 40);
text("B: "+ floor(map(b, 0, 360, 0, 255)), 10, 6
```

#### Common Ground

When using an external power supply the LEDs, the board and the supply need to be connected on their GND (it is called common ground). If not the LEDs will be wonky.

#### Power Supply

We currently have 5V 2A power supplies at hand. This means we can run around 30 LEDs at full capacity. If you need more LEDs add more Amps.

```plain
Total length: 40 meters
Light source: F8 RGB with integrated WS2811 IC
Number of LEDs: 50 LEDs per strand
Operating voltage: DC 5V
Power: 0.3 W per LED
Lamp spacing: 8cm
Hole diameter: 12 mm
Connection: Red: +5V; White: DATA; Blue: GND


Current per LED = 0,3W ÷ 5V = 0,06A = 60mA
50 LEDS × 60 mA ÷ 1,000 = 3 Amps minimum
30 LEDS × 60 mA ÷ 1,000 = 1.8 Amps minimum
```

- LEDS: https://amzn.eu/d/d1sZh2n
- Power Supply: https://amzn.eu/d/efzY4bn

To learn more about connecting LEDs (why the capacitor on the power supply, why the resistor on the data pin) read Adafruits [LED überguide!](https://learn.adafruit.com/adafruit-neopixel-uberguide/powering-neopixels)
