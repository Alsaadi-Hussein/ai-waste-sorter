"""Draw a frame and text on the Waveshare 2.42" SSD1309 OLED over SPI (luma.oled)."""
import time

from luma.core.interface.serial import spi
from luma.core.render import canvas
from luma.oled.device import ssd1309

serial = spi(port=0, device=0, gpio_DC=25, gpio_RST=27)
device = ssd1309(serial, width=128, height=64)

with canvas(device) as draw:
    draw.rectangle(device.bounding_box, outline="white")
    draw.text((20, 18), "AI Waste Sorter", fill="white")
    draw.text((20, 36), "Pi 5 + OLED", fill="white")

print("Showing test screen, Ctrl+C to stop")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    pass
