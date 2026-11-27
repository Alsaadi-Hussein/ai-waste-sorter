# ♻️ AI Waste Sorter · فرّازة النفايات الذكية

**A Raspberry Pi 5 bin that looks at each piece of waste with a camera, classifies it on-device with a neural network, and drops it into one of four bins.**

حاوية ذكية مبنية على Raspberry Pi 5. الكاميرا تصوّر كل قطعة نفايات، والذكاء الاصطناعي يصنّفها على الجهاز نفسه بدون إنترنت، وبعدين القاعدة الدوّارة توصّلها للحاوية الصحيحة من أصل أربع حاويات.

> **الحالة:** قيد التطوير · الكاميرا والذكاء الاصطناعي ✅ · حساس IR والشاشة ✅ · الحركة والبوابة ⏳
> **Status:** Work in progress · Vision & AI ✅ · IR trigger & status display ✅ · Motion & gate ⏳

| | |
|---|---|
| 🧠 **On-device inference** | EfficientNetB0 · ONNX Runtime · **0.08 s** per image on Pi 5 CPU |
| 🎯 **First on-device trial** | **9 / 9** correct decisions (operator-verified, 23 Nov 2026) |
| 🗂️ **Classes** | Plastic · Paper · Organic · Other |
| 🔧 **Role** | Hardware, electronics & Raspberry Pi integration — **Hussein Alsaadi** |

---

## كيف يشتغل · How it works

**Hands-free cycle:** an item is placed → the IR sensor fires → the camera captures → the model classifies on the Pi → the LCD shows the bin and confidence.

```mermaid
flowchart LR
  IR["IR sensor<br/>object detected"] --> CAM["5MP camera<br/>+ LED lighting"]
  CAM --> PI["Raspberry Pi 5<br/>ONNX model"]
  PI --> POL{"Decision policy<br/>per-class thresholds"}
  POL --> STEP["Stepper motor<br/>rotates to target bin"]
  HALL["Hall sensor<br/>zero position"] --> STEP
  STEP --> GATE["Two servos<br/>open the gate"]
  GATE --> BIN[("4 bins")]
```

### قاعدة القرار · Decision policy

The system prefers a safe **Other** over a wrong bin: if the strongest primary class does not clear its own threshold, the item goes to *Other*.

```mermaid
flowchart TD
  P["4 class probabilities"] --> W["Highest of<br/>Plastic / Paper / Organic"]
  W --> T{"Above its threshold?<br/>0.84 · 0.66 · 0.42"}
  T -- yes --> OK["Bin of that class"]
  T -- no --> OT["Other bin"]
```

---

## النتائج · Results

**First on-device trial — Raspberry Pi 5, 23 Nov 2026**

| # | Plastic | Paper | Organic | Other | Decision |
|---|---:|---:|---:|---:|---|
| 1 | **98.1%** | 0.2% | 0.5% | 1.2% | Plastic |
| 2 | **97.9%** | 0.1% | 0.6% | 1.4% | Plastic |
| 3 | 5.3% | **85.0%** | 0.6% | 9.2% | Paper |
| 4 | 8.5% | **80.8%** | 1.0% | 9.7% | Paper |
| 5 | 35.6% | 53.6% | 6.1% | 4.7% | Other *(paper below its 0.66 threshold)* |
| 6 | 7.2% | 17.2% | 1.1% | **74.5%** | Other |
| 7 | 0.6% | **89.7%** | 3.7% | 6.0% | Paper |
| 8 | 0.4% | 31.0% | 4.6% | **64.0%** | Other |
| 9 | 0.6% | 1.2% | 2.9% | **95.4%** | Other |

```mermaid
pie title Average cycle time 2.95 s
  "Camera start + capture 2.64 s" : 2.64
  "Checks, preprocessing, saving 0.23 s" : 0.23
  "Model inference 0.08 s" : 0.08
```

> Small single-session test (same place, light and background). It shows the pipeline works on the device; it is **not** an accuracy benchmark. The full test plan is in [`docs/test-plan.md`](docs/test-plan.md).

التفاصيل الكاملة بملف [`docs/results/2026-11-23-first-trial.md`](docs/results/2026-11-23-first-trial.md).

---

## الهاردوير · Hardware

| Part | Notes |
|---|---|
| Raspberry Pi 5 | Main controller, runs the model on CPU |
| 5MP camera (OV5647) | CSI, 15-pin → 22-pin "Standard–Mini" cable |
| Stepper + driver | Rotates the bin carousel *(planned)* |
| Hall sensor + magnet | Homing / zero position *(planned)* |
| IR sensor HW-201 | Triggers each capture automatically ✅ |
| 2× servo | Two-flap gate *(planned)* |
| LCD 16×2 + PCF8574 (I2C) | Status display: READY / SCANNING / result ✅ |

Wiring and GPIO map: [`docs/hardware/wiring.md`](docs/hardware/wiring.md)

![Wiring overview](docs/hardware/wiring.svg)

---

## الخط الزمني · Timeline

The build log lives in [`TIMELINE.md`](TIMELINE.md), updated with every milestone.

| Date | Milestone |
|---|---|
| 2026-11-19 | Camera connected to Pi 5, first captures |
| 2026-11-19 → 21 | OLED display bring-up and hardware debugging |
| 2026-11-21 | AI package verified & prepared for Pi 5 (Python 3.13, ARM64) |
| 2026-11-22 | Mechanical design review (20 STL parts) |
| 2026-11-23 | **First on-device classification: 9/9** |
| 2026-11-27 | **Hands-free sorting:** IR trigger → camera → AI → LCD result |
| next | Persistent camera, stepper + Hall homing, gate, KiCad board |

---

## المستودع · Repository

```
├── pi/
│   ├── sorter/      # Pi 5 integration: IR-triggered sorter, LCD driver, setup scripts
│   ├── ir/          # IR sensor check
│   └── oled/        # SPI OLED bring-up (replaced by I2C LCD)
├── docs/
│   ├── hardware/    # wiring, GPIO map
│   ├── results/     # test reports
│   └── test-plan.md
└── TIMELINE.md
```

> **Not included:** the trained model, its training data and the AI team's runtime code are private and are not part of this repository. The scripts in `pi/sorter/` are the integration layer and need that private package to run.

---

## الحقوق · Rights

© 2026 Hussein Alsaadi. **All rights reserved.** This repository is published to showcase the work. It is **not** open source: no permission is granted to copy, modify, redistribute or use it commercially. See [LICENSE](LICENSE).

Contact: [GitHub @Alsaadi-Hussein](https://github.com/Alsaadi-Hussein)
