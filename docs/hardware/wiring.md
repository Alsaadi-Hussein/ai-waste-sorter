# Wiring & GPIO map

![Wiring overview](wiring.svg)

## Connected and tested

**Camera** — CSI (CAM/DISP 0). Narrow 22-pin end in the Pi 5 with the gold contacts facing the Ethernet port; wide 15-pin end in the camera with contacts facing the camera board.

**OLED (Waveshare 2.42", SSD1309, 4-wire SPI)**

| OLED | Pi 5 pin | Function |
|---|---|---|
| VCC | 1 | 3.3 V |
| GND | 6 | GND |
| DIN | 19 | GPIO10 · MOSI |
| CLK | 23 | GPIO11 · SCLK |
| CS | 24 | GPIO8 · CE0 |
| DC | 22 | GPIO25 |
| RST | 13 | GPIO27 |

## Planned (proposed allocation)

| Function | GPIO | Pin | Notes |
|---|---|---|---|
| IR object sensor | 17 | 11 | Digital input, triggers capture |
| Hall sensor (homing) | 22 | 15 | A3144 / KY-003, 3.3 V |
| Stepper STEP | 23 | 16 | Driver TBD (TMC2209 recommended) |
| Stepper DIR | 24 | 18 | |
| Stepper EN | 5 | 29 | |
| Servo A (gate) | 12 | 32 | Hardware PWM |
| Servo B (gate) | 13 | 33 | Hardware PWM |
| LED lighting | 18 | 12 | Through a logic-level MOSFET |

These avoid the SPI0 pins used by the display. Final pins will be fixed on the KiCad carrier board.

## Stepper homing
At start-up the carousel turns slowly until the magnet passes the Hall sensor: that is position zero. Each bin is then a fixed number of steps away (a quarter turn apart), and the counter is re-zeroed every time the magnet passes the sensor to cancel any missed steps.
