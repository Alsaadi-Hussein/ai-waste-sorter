# Build timeline · الخط الزمني

Every milestone of the AI Waste Sorter, newest first.

## 2026-11-27 — Hands-free sorting ✅
- **IR trigger:** HW-201 obstacle sensor on GPIO17 (3.3 V). An item must stay in view 0.4 s before capture, so passing hands don't trigger it.
- **Status display:** the SPI OLED was dropped and replaced by a 16×2 LCD on I2C (PCF8574), driven by a small dependency-free driver (`pi/sorter/lcd1602.py`).
- **`sort_ir.py`:** place an item → IR fires → camera captures → model classifies → LCD shows `READY` / `SCANNING...` / `PLASTIC 98%` with cycle time. Every attempt is saved for review and training.
- **Trial (20 attempts):** with an item in view 9/14 correct, 2 safely sent to *Other*, 3 wrong (blurred, folded paper). Six triggers had no item in the camera's view. Report: [`docs/results/2026-11-27-ir-trial.md`](docs/results/2026-11-27-ir-trial.md)
- Lesson from the OLED: the vendor demo runs SPI at 1 MHz, while our first code used the library default, which is much faster than long jumper wires allow.

## 2026-11-23 — Project published
- Repository opened as a public portfolio of the build (all rights reserved).

## 2026-11-23 — First on-device classification ✅
- AI package installed **offline** on Raspberry Pi 5 (ONNX Runtime 1.22.0, Python 3.13.5) after the Pi's internet proved unreliable.
- Interactive sorting loop (`pi/sorter/sort_loop.py`) running with the real camera.
- **9 / 9** decisions correct in the first session (operator-verified). Model inference **0.08 s** per image.
- Found: 89% of each cycle is camera start-up, so the next step is a persistent camera.
- Report: [`docs/results/2026-11-23-first-trial.md`](docs/results/2026-11-23-first-trial.md)

## 2026-11-22 — Mechanical design review
- Checked all 20 STL parts of the reference mechanical design: dimensions, watertightness, interference after assembly, wall thickness and printability.
- Result: assembly is clean (no interference), but the bin wall is 0.33 mm (vase-mode only) and the design has no mounts for Pi 5, camera or lighting. New mounts needed.
- Defined the homing method: Hall sensor + magnet for the stepper zero position.

## 2026-11-21 — AI package ready for Pi 5
- Verified the model package (checksums, model load, smoke test) on Python 3.13.
- Added a Pi 5 setup script, an offline installer and the interactive sorting loop.

## 2026-11-19 → 2026-11-21 — Display bring-up
- Waveshare 2.42" SSD1309 OLED over SPI: wiring, SPI enable, `luma.oled`, raw SPI test, GPIO continuity test with a multimeter.
- Power and all signal lines verified at the display; display still dark with the vendor's own demo, so it is being returned for replacement.

## 2026-11-19 — Camera on Pi 5
- 5MP camera connected with a 15-pin → 22-pin cable; first captures with `rpicam-still`.

## Next
- [x] IR trigger
- [ ] Persistent camera (target: under 1 s per item)
- [ ] Fixed imaging chamber with IR and camera aligned
- [ ] Empty-frame check before choosing a bin
- [ ] Stepper + Hall homing, two-servo gate
- [ ] Wider test campaign ([`docs/test-plan.md`](docs/test-plan.md))
- [ ] Pi 5 carrier board in KiCad
- [ ] Mechanical assembly and full-system test
