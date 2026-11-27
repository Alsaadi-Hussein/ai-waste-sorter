"""Automatic sorting: the IR sensor triggers the camera, the LCD shows the result.

IR  HW-201: VCC->pin 17 (3.3V), GND->pin 9, OUT->pin 11 (GPIO17). OUT goes LOW when an object is in front.
LCD 16x2 I2C (PCF8574): VCC->pin 1 (3.3V), GND->pin 6, SDA->pin 3, SCL->pin 5. Enable I2C first.
"""

import time
from datetime import datetime
from pathlib import Path

from gpiozero import DigitalInputDevice

from pi_camera_trial import run_trial
from sort_loop import show

from lcd1602 import LCD1602

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
SETTLE_S = 0.4      # object must stay in front this long before capture
COOLDOWN_S = 1.0    # pause after the object leaves

ir = DigitalInputDevice(17, pull_up=True, bounce_time=0.05)  # active = LOW = object present

LCD_ADDRESS = 0x27   # change to 0x3F if i2cdetect shows 3f
lcd = LCD1602(LCD_ADDRESS)


def screen(line1, line2=""):
    lcd.write(line1, line2)


def new_folder():
    RESULTS.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    folder, n = RESULTS / f"ir_{stamp}", 1
    while folder.exists():
        n += 1
        folder = RESULTS / f"ir_{stamp}_{n}"
    return folder


def main():
    print("Ready. Put an item in front of the IR sensor (Ctrl+C to quit)")
    screen("READY", "Place one item")
    while True:
        ir.wait_for_active()
        time.sleep(SETTLE_S)
        if not ir.is_active:
            continue                      # passed by, not placed
        screen("SCANNING...", "Hold still")
        folder = new_folder()
        record = run_trial(ROOT, folder, object_present=True, threads=4)
        show(record, folder)
        if record["technical_hold"]:
            screen("HOLD", record["reason"][:16])
        else:
            p = record["prediction"]
            top = max(p["original_p4"].values())
            secs = record["timings_ms"]["total_before_write"] / 1000
            screen(f"{record['bin'].upper()} {top:.0%}", f"time {secs:.1f}s")
        ir.wait_for_inactive()
        time.sleep(COOLDOWN_S)
        screen("READY", "Place one item")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    finally:
        lcd.off()
        print("Bye")
