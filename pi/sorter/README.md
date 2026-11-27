# Pi 5 sorter integration

Integration layer between the camera, the (private) AI package and the operator.

| File | Purpose |
|---|---|
| `sort_ir.py` | Hands-free sorter: IR sensor triggers the capture, LCD shows READY / SCANNING / result |
| `lcd1602.py` | Minimal 16×2 LCD driver over I2C (PCF8574), only needs `smbus2` |
| `lcd_test.py` | LCD wiring and contrast check |
| `sort_loop.py` | Interactive supervised loop: press Enter to capture, prints bin, class probabilities and timing, saves each attempt to its own folder |
| `setup_pi.sh` | One-shot setup on Pi 5 (venv, packages, package verification, smoke test, camera check) |
| `setup_pi_offline.sh` | Same, installing from bundled ARM64 wheels for Pis without reliable internet |

These scripts expect the private model package next to them (`pi_camera_trial.py`, model file, manifest). That package is not published.
