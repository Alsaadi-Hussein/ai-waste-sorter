# Wiring & GPIO map

![Wiring overview](wiring.svg)

## Connected and tested

**Camera** — CSI (CAM/DISP 0). Narrow 22-pin end in the Pi 5 with the gold contacts facing the Ethernet port; wide 15-pin end in the camera with contacts facing the camera board.

**IR object sensor (HW-201)** — triggers each capture

| Sensor | Pi 5 pin | Function |
|---|---|---|
| VCC | 17 | 3.3 V (keeps the OUT signal at a safe 3.3 V) |
| GND | 9 | GND |
| OUT | 11 | GPIO17 · LOW when an object is in front |

**Status display — LCD 16×2 with PCF8574 I2C backpack** (replaced the SPI OLED)

| LCD | Pi 5 pin | Function |
|---|---|---|
| GND | 6 | GND |
| VCC | 1 | 3.3 V (backpack pull-ups would put 5 V on SDA/SCL if powered from 5 V) |
| SDA | 3 | GPIO2 · I2C1 SDA |
| SCL | 5 | GPIO3 · I2C1 SCL |

I2C address 0x27 (some backpacks use 0x3F). Contrast is set with the blue trimmer on the backpack.

## Planned (proposed allocation)

| Function | GPIO | Pin | Notes |
|---|---|---|---|
| Hall sensor (homing) | 22 | 15 | A3144 / KY-003, 3.3 V |
| Stepper STEP | 23 | 16 | Driver TBD (TMC2209 recommended) |
| Stepper DIR | 24 | 18 | |
| Stepper EN | 5 | 29 | |
| Servo A (gate) | 12 | 32 | Hardware PWM |
| Servo B (gate) | 13 | 33 | Hardware PWM |
| LED lighting | 18 | 12 | Through a logic-level MOSFET |

These avoid the I2C pins used by the display. Final pins will be fixed on the KiCad carrier board.

## Stepper homing
At start-up the carousel turns slowly until the magnet passes the Hall sensor: that is position zero. Each bin is then a fixed number of steps away (a quarter turn apart), and the counter is re-zeroed every time the magnet passes the sensor to cancel any missed steps.
