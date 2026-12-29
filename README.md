# blinkenlichten @fhp

These examples light up a string of 5 V WS2811 LEDs. Each LED can show a different color. The board runs the animation, even without Wi-Fi.

![LED animation](./docs/images/blinkenlichten.gif)

## Choose one board

| Board and setup guide | Code | LEDs | Data pin |
| --- | --- | ---: | --- |
| [ESP32-C6](docs/esp32-c6.md) | [C++ with PlatformIO](esp32-c6/src/main.cpp) | 4 | GPIO23 |
| [Plasma Stick 2040 W](docs/plasma-stick.md) | [MicroPython](plasma-stick/main.py) | 3 | DATA (GP15) |
| [Arduino Uno R4](#fastled-starter) | [Arduino IDE](blinkenlichten.ino) | 30 | D3 |

On GitHub, choose **Code → Download ZIP** and unzip the project. Follow your board’s guide to wire the LEDs and upload the code. The LEDs should fade in and out one at a time.

## Web controls (optional)

The ESP32-C6 and Plasma Stick also accept commands over Wi-Fi. Your computer serves the [web page](web/). Open it in a browser on the same computer, a phone, a tablet or another device.

Each board works independently. **Skip Wi-Fi setup for offline use.** For web control, follow only your board’s guide:

- [ESP32-C6](docs/esp32-c6.md#run-the-controller): configure Wi-Fi in `esp32-c6/src/` before building.
- [Plasma Stick](docs/plasma-stick.md#optional-wi-fi): configure Wi-Fi in `plasma-stick/` and copy the settings to the Pico.

Use the same trusted network for all devices. The controls have no login. Install [Node.js LTS](https://nodejs.org/), open a terminal in the project folder and run:

```sh
cd web
npm ci
npm run dev -- --host
```

Leave the terminal open. Use the **Local** address on this computer or the **Network** address on another device. Choose a color and try **Pulse**. If you see **Preview only**, the page is not connected to the board.

You can also send HTTP commands from your own program. See the [ESP32-C6](docs/esp32-c6.md#http-api) or [Plasma Stick](docs/plasma-stick.md#http-api) examples.

## FastLED Starter

The Arduino Uno R4 example runs without web controls.

1. Disconnect power. Wire D3 through a 330 Ω resistor to the first LED’s data input (`DIN`). Connect the board and LEDs to a common ground.
2. Power the Uno by USB and the LEDs with a 5 V supply. **Skip the red wire to VIN in the diagram.**
3. In the [Arduino IDE](https://www.arduino.cc/en/software/), install Arduino UNO R4 Boards and the [FastLED](https://github.com/FastLED/FastLED) library.
4. Rename the project folder to `blinkenlichten` and open [blinkenlichten.ino](blinkenlichten.ino). Set `NUM_LEDS` to your LED count and `LED_PIN` to your data pin.
5. Select your board and port, then click **Upload**.

![Arduino Uno wiring for a 5 V LED strip](./docs/images/fastled_starter_bb.png)

### LED basics

#### RGB vs HSV

RGB describes red, green and blue. HSV describes hue, saturation and brightness. FastLED uses 0–255 for each HSV value. These examples convert hue from 0–360 and saturation and brightness from 0–100.

In p5.js:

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
	text(`S: ${floor(map(s, 0, 100, 0, 255))}`, 10, 30);
	text(`B: ${floor(map(b, 0, 100, 0, 255))}`, 10, 50);
}
```

In Processing:

```java
float h = 330;
float s = 80;
float b = 80;
colorMode(HSB, 360, 100, 100);
color c = color(h,s,b);

background(c);
text("H: "+floor(map(h, 0, 360, 0, 255)), 10, 20);
text("S: "+floor(map(s, 0, 100, 0, 255)), 10, 40);
text("B: "+floor(map(b, 0, 100, 0, 255)), 10, 60);
```

#### Common Ground

Connect the board’s ground (`GND`), the LEDs’ ground and the power supply’s negative terminal. This gives the data signal a shared reference.

#### Power Supply

Each LED below can draw up to 60 mA at full white. Use a regulated 5 V DC plug-in supply rated above the total LED current. A 2 A supply can power about 30 of these LEDs. For 100 LEDs (about 6 A), use a supply such as the [Adafruit 658 (5 V, 10 A)](https://www.digikey.de/de/products/detail/adafruit-industries-llc/658/5774322) with the fused wiring shown in the [ESP32-C6](docs/esp32-c6.md#plan-for-100-pixels) or [Plasma Stick](docs/plasma-stick.md#plan-for-100-pixels) guide.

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

[Adafruit’s wiring guide](https://learn.adafruit.com/adafruit-neopixel-uberguide/powering-neopixels) explains the capacitor and data resistor.
