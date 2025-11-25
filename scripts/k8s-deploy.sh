#!/usr/bin/env bash
set -euo pipefail

echo "[k8s-deploy] Aplicando manifests..."
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

echo "[k8s-deploy] Esperando a que el deployment esté listo..."
kubectl rollout status deployment/observability-app

echo "[k8s-deploy] Listo."
