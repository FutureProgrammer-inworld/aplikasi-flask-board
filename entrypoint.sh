#!/bin/sh
set -e

# Jika file DB belum ada, coba jalankan init-db (idempotent)
if [ ! -f /flask/board.sqlite ]; then
  echo "Database tidak ditemukan. Mencoba init-db..."
  python -m flask --app board init-db || true
fi

# jalankan flask
exec python -m flask run --host=0.0.0.0 --port=5000
