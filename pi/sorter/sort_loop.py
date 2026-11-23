"""Interactive supervised sorting loop for Raspberry Pi 5.

Wraps pi_camera_trial.run_trial without changing it: every press of Enter is the
operator's confirmation that ONE complete object is in front of the camera.
Each attempt gets its own new results folder with result.json and evidence images.
"""

import argparse
from collections import Counter
from datetime import datetime
from pathlib import Path

from pi_camera_trial import run_trial

BIN_AR = {"Plastic": "بلاستيك", "Paper": "ورق", "Organic": "عضوي", "Other": "أخرى"}
CLASS_AR = {"plastic": "بلاستيك", "paper": "ورق", "organic": "عضوي", "other": "أخرى"}


def next_folder(base):
    base.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    number = 1
    while True:
        folder = base / f"pi_{stamp}_{number:02d}"
        if not folder.exists():
            return folder
        number += 1


def show(record, folder):
    print("-" * 44)
    if record["technical_hold"]:
        print("HOLD  (توقف تقني، ماكو صندوق)")
        print("السبب:", record["reason"])
        detail = record["prediction"].get("detail")
        if detail:
            print("التفاصيل:", detail)
    else:
        p = record["prediction"]
        print(f"الصندوق: {record['bin']}  ({BIN_AR[record['bin']]})")
        print(f"أعلى فئة أساسية: {p['primary_winner']}  "
              f"درجتها {p['primary_score']:.2f}  عتبتها {p['primary_cutoff']:.2f}")
        for name, value in p["original_p4"].items():
            bar = "#" * round(value * 30)
            print(f"  {name:<8} {value:7.1%}  {bar}")
    t = record["timings_ms"]
    parts = []
    for key, label in (("capture", "تصوير"), ("onnx_cpu_inference", "النموذج"), ("total_before_write", "الكلي")):
        if t.get(key) is not None:
            parts.append(f"{label} {t[key] / 1000:.2f}s")
    if parts:
        print("الوقت:", " | ".join(parts))
    print("محفوظ في:", folder / "result.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--camera", type=int, default=0, help="Camera number from rpicam-hello --list-cameras")
    parser.add_argument("--threads", type=int, choices=range(1, 5), default=4, help="CPU threads for the model (Pi 5 has 4)")
    parser.add_argument("--results", type=Path, default=Path("results"), help="Folder that collects all attempts")
    args = parser.parse_args()
    if args.camera < 0:
        parser.error("--camera must be a nonnegative integer")

    root = Path(__file__).resolve().parent
    base = args.results.resolve()
    tally = Counter()
    print("فرز تجريبي بإشراف المشغّل. كل ضغطة Enter معناها: أكو غرض واحد كامل قدام الكاميرا.")
    print("سكّر أي برنامج ثاني يستخدم الكاميرا (rpicam-hello مثلاً) قبل البدء.")

    while True:
        try:
            answer = input("\nحط الغرض واضغط Enter للتصوير، أو q للخروج: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if answer in {"q", "quit", "exit"}:
            break
        folder = next_folder(base)
        print("جاري التصوير... لا تحرّك الغرض")
        try:
            record = run_trial(root, folder, object_present=True, camera_index=args.camera, threads=args.threads)
        except KeyboardInterrupt:
            print("\nانلغت هاي المحاولة")
            continue
        show(record, folder)
        tally[record["bin"] or "HOLD"] += 1

    if tally:
        print("\nملخص الجلسة:", ", ".join(f"{name}: {count}" for name, count in tally.items()))
    print("مع السلامة")


if __name__ == "__main__":
    main()
