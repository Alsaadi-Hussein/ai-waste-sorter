#!/usr/bin/env bash
# One-time setup for Raspberry Pi 5 (Raspberry Pi OS 64-bit).
# Run from inside this folder:  bash setup_pi.sh
set -e
cd "$(dirname "$0")"

echo "== 1) فحص النظام =="
arch=$(dpkg --print-architecture)
echo "Architecture: $arch"
if [ "$arch" != "arm64" ]; then
  echo "خطأ: النموذج يحتاج Raspberry Pi OS نسخة 64-bit (arm64)."
  exit 1
fi
python3 -c 'import sys; assert sys.version_info >= (3, 11), "Python 3.11+ required"; print("Python", sys.version.split()[0])'

echo "== 2) أدوات النظام (venv و rpicam) =="
sudo apt update
sudo apt install -y python3-venv rpicam-apps

echo "== 3) بيئة بايثون خاصة بالنموذج (.venv) =="
if [ ! -d .venv ]; then
  python3 -m venv --system-site-packages .venv
fi
. .venv/bin/activate
python -m pip install --timeout 120 --retries 10 --resume-retries 10 --only-binary=:all: -r requirements-pi.txt
python -c "import onnxruntime, numpy, PIL; print(\"onnxruntime\", onnxruntime.__version__, \"| numpy\", numpy.__version__, \"| Pillow\", PIL.__version__)"

echo "== 4) فحص الحزمة والنموذج =="
python verify_package.py
python smoke_camera_trial.py > smoke_result.json
echo "smoke test: OK (smoke_result.json)"

echo "== 5) فحص الكاميرا =="
rpicam-hello --list-cameras || true

echo
echo "خلص التنصيب. للتشغيل:"
echo "  . .venv/bin/activate"
echo "  python sort_loop.py"
