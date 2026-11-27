"""HW-201 IR obstacle sensor check: VCC->pin 17 (3.3V), GND->pin 9, OUT->pin 11 (GPIO17)."""
from signal import pause

from gpiozero import DigitalInputDevice

ir = DigitalInputDevice(17, pull_up=True, bounce_time=0.05)  # OUT is LOW when an object is in front
ir.when_activated = lambda: print("object detected")
ir.when_deactivated = lambda: print("clear")
print("Move your hand in front of the sensor (Ctrl+C to quit)")
pause()
