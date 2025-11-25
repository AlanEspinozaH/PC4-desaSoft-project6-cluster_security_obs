#!/usr/bin/env bash
set -euo pipefail

# Directorio de salida
OUT_DIR="${1:-observability/logs}"
mkdir -p "$OUT_DIR"

echo "[collect-logs] Guardando logs en $OUT_DIR"

# Obtiene el pod por label
POD_NAME=$(kubectl get pod -l app=observability-app -o jsonpath='{.items[0].metadata.name}')

kubectl logs "$POD_NAME" > "$OUT_DIR/app-logs-$(date +%Y%m%d-%H%M%S).log"

echo "[collect-logs] Listo."
