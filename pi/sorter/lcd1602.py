"""Minimal driver for a 16x2 HD44780 LCD with a PCF8574 I2C backpack (no extra installs; uses smbus2)."""
import time

from smbus2 import SMBus

RS, EN, BL = 0x01, 0x04, 0x08


class LCD1602:
    def __init__(self, address=0x27, bus=1):
        self.addr = address
        self.bus = SMBus(bus)
        self.backlight = BL
        time.sleep(0.05)
        for nibble in (0x30, 0x30, 0x30, 0x20):   # wake up, switch to 4-bit mode
            self._write4(nibble)
            time.sleep(0.005)
        for cmd in (0x28, 0x0C, 0x06, 0x01):      # 2 lines, display on, cursor right, clear
            self._command(cmd)
        time.sleep(0.002)

    def _raw(self, value):
        self.bus.write_byte(self.addr, value | self.backlight)

    def _write4(self, value):
        self._raw(value)
        self._raw(value | EN)
        time.sleep(0.0005)
        self._raw(value & ~EN)
        time.sleep(0.0001)

    def _send(self, value, mode):
        self._write4((value & 0xF0) | mode)
        self._write4(((value << 4) & 0xF0) | mode)

    def _command(self, cmd):
        self._send(cmd, 0)

    def clear(self):
        self._command(0x01)
        time.sleep(0.002)

    def write(self, line1="", line2=""):
        for row, text in ((0x80, line1), (0xC0, line2)):
            self._command(row)
            for ch in text.ljust(16)[:16]:
                self._send(ord(ch) if ord(ch) < 128 else ord("?"), RS)

    def off(self):
        self.clear()
        self.backlight = 0
        self._raw(0)
        self.bus.close()
