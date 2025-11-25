#!/usr/bin/env bash
set -euo pipefail

OUT_DIR="${1:-observability/metrics}"
mkdir -p "$OUT_DIR"

echo "[collect-metrics] Guardando métricas en $OUT_DIR"

POD_NAME=$(kubectl get pod -l app=observability-app -o jsonpath='{.items[0].metadata.name}')

# Port-forward temporal en background
kubectl port-forward "pod/$POD_NAME" 9000:8000 >/tmp/port-forward.log 2>&1 &
PF_PID=$!

# Esperar 2-3 segundos
sleep 3

curl -s http://127.0.0.1:9000/metrics > "$OUT_DIR/metrics-$(date +%Y%m%d-%H%M%S).txt"

kill "$PF_PID" || true

echo "[collect-metrics] Listo."
