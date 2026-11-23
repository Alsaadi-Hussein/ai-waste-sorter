"""Toggle each OLED signal line so it can be checked with a multimeter at the display side.

Disable SPI first (raspi-config) so the SPI pins can be driven as plain GPIO.
"""
import time

from gpiozero import DigitalOutputDevice

PINS = [("RST", 27, 13), ("DC", 25, 22), ("CS", 8, 24), ("CLK", 11, 23), ("DIN", 10, 19)]

for name, gpio, physical in PINS:
    line = DigitalOutputDevice(gpio)
    print(f"\n>>> {name} (Pi pin {physical}): measure at the display's {name} pin")
    for _ in range(8):
        line.toggle()
        print("   ", int(line.value))
        time.sleep(1.5)
    line.close()

print("\nDone")
