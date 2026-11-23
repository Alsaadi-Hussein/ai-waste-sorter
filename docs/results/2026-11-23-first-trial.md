# First on-device trial — 2026-11-23

## Setup
| Item | Value |
|---|---|
| Device | Raspberry Pi 5, Raspberry Pi OS 64-bit (Debian trixie) |
| Python / runtime | 3.13.5 · onnxruntime 1.22.0 · numpy 2.2.4 · Pillow 11.1.0 |
| Model | EfficientNetB0 (ONNX), 4 classes, policy 52 |
| Camera | 5MP CSI camera, full-sensor capture with `rpicam-still` |
| Program | `pi/sorter/sort_loop.py`, 4 CPU threads |
| Session | 03:27–03:29, single place, room lighting |

## Results
| # | Plastic | Paper | Organic | Other | Decision |
|---|---:|---:|---:|---:|---|
| 1 | 98.1% | 0.2% | 0.5% | 1.2% | Plastic |
| 2 | 97.9% | 0.1% | 0.6% | 1.4% | Plastic |
| 3 | 5.3% | 85.0% | 0.6% | 9.2% | Paper |
| 4 | 8.5% | 80.8% | 1.0% | 9.7% | Paper |
| 5 | 35.6% | 53.6% | 6.1% | 4.7% | Other |
| 6 | 7.2% | 17.2% | 1.1% | 74.5% | Other |
| 7 | 0.6% | 89.7% | 3.7% | 6.0% | Paper |
| 8 | 0.4% | 31.0% | 4.6% | 64.0% | Other |
| 9 | 0.6% | 1.2% | 2.9% | 95.4% | Other |

Items included a plastic bottle, a paper notebook and a metal tray (correctly sent to *Other*, since there is no metal class). All nine decisions were judged correct by the operator during the session.

## Timing (seconds)
| | Min | Avg | Max |
|---|---:|---:|---:|
| Capture | 2.57 | 2.64 | 2.95 |
| Model | 0.08 | 0.08 | 0.08 |
| Total cycle | 2.87 | 2.95 | 3.31 |

## Takeaways
- The full pipeline runs on the Pi 5 CPU; inference is not the bottleneck.
- Camera start-up dominates the cycle → keep the camera running and trigger by IR.
- Nine images in one setting is a smoke test, not an accuracy figure. Organic items were not tested yet.

## Issues met
| Issue | Fix |
|---|---|
| pip downloads timing out on the Pi | Offline installer with bundled ARM64 wheels |
| `pip check` failing on unrelated system packages | Replaced by a direct import check |
| One freeze while powered from a laptop port | Suspected power; official 27 W supply to be used |
