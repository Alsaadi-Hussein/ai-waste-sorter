#!/usr/bin/env bash
# Offline setup for Raspberry Pi 5: installs from ./wheelhouse, no internet needed.
# Run from inside this folder:  bash setup_pi_offline.sh
set -e
cd "$(dirname "$0")"

echo "== 1) فحص النظام =="
arch=$(dpkg --print-architecture)
echo "Architecture: $arch"
[ "$arch" = "arm64" ] || { echo "خطأ: يحتاج Raspberry Pi OS نسخة 64-bit"; exit 1; }
python3 -c 'import sys; assert sys.version_info[:2] == (3, 13), "wheelhouse is built for Python 3.13, found " + sys.version.split()[0]; print("Python", sys.version.split()[0])'
command -v rpicam-still >/dev/null || echo "تنبيه: rpicam-still مو موجود. نصّبه لاحقاً بـ: sudo apt install rpicam-apps"

echo "== 2) بيئة بايثون (.venv) =="
rm -rf .venv
python3 -m venv --system-site-packages .venv
. .venv/bin/activate

echo "== 3) تنصيب المكتبات من الملفات المحلية (بدون إنترنت) =="
python -m pip install --no-index --find-links wheelhouse -r requirements-pi.txt
python -c "import onnxruntime, numpy, PIL; print(\"onnxruntime\", onnxruntime.__version__, \"| numpy\", numpy.__version__, \"| Pillow\", PIL.__version__)"

echo "== 4) فحص الحزمة والنموذج =="
python verify_package.py
python smoke_camera_trial.py > smoke_result.json
echo "smoke test: OK"

echo "== 5) فحص الكاميرا =="
rpicam-hello --list-cameras || true

echo
echo "خلص التنصيب. للتشغيل:"
echo "  . .venv/bin/activate"
echo "  python sort_loop.py"
