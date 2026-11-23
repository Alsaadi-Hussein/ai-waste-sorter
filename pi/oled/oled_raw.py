"""Library-free SSD1309 check over spidev: lights every pixel, then a stripe pattern.

Isolates display/wiring faults from library issues.
"""
import time

import spidev
from gpiozero import DigitalOutputDevice

dc = DigitalOutputDevice(25)   # pin 22
rst = DigitalOutputDevice(27)  # pin 13

bus = spidev.SpiDev()
bus.open(0, 0)                 # CE0, pin 24
bus.max_speed_hz = 1_000_000
bus.mode = 0


def cmd(*codes):
    dc.off()
    bus.writebytes(list(codes))


def data(buf):
    dc.on()
    for i in range(0, len(buf), 4096):
        bus.writebytes(buf[i:i + 4096])


rst.on(); time.sleep(0.01)
rst.off(); time.sleep(0.05)
rst.on(); time.sleep(0.1)

cmd(0xAE)
cmd(0xD5, 0x80); cmd(0xA8, 0x3F); cmd(0xD3, 0x00); cmd(0x40)
cmd(0xA1); cmd(0xC8); cmd(0xDA, 0x12)
cmd(0x81, 0xFF); cmd(0xD9, 0xF1); cmd(0xDB, 0x40)
cmd(0x20, 0x00); cmd(0x21, 0, 127); cmd(0x22, 0, 7)
cmd(0xA6); cmd(0xAF)

print("Test 1: all pixels on")
cmd(0xA5)
time.sleep(5)

print("Test 2: stripe pattern")
cmd(0xA4)
data([0xAA, 0x55] * 512)
time.sleep(10)

cmd(0xAE)
print("Done")
