"""Quick LCD1602 check. Change ADDRESS if i2cdetect shows 3f instead of 27."""
import time
from lcd1602 import LCD1602

ADDRESS = 0x27
lcd = LCD1602(ADDRESS)
lcd.write("AI Waste Sorter", "LCD test OK")
print("Text sent. Turn the blue screw on the back if you see only blocks or nothing.")
time.sleep(10)
lcd.off()
