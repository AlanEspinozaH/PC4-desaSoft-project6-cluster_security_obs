#!/usr/bin/env bash
set -euo pipefail

echo "[k8s-clean] Eliminando recursos..."
kubectl delete -f k8s/service.yaml --ignore-not-found
kubectl delete -f k8s/deployment.yaml --ignore-not-found

echo "[k8s-clean] Listo."

