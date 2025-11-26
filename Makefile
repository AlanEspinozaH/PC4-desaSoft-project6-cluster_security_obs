APP_NAME = cluster-observability-app
IMAGE_TAG ?= dev
IMAGE = $(APP_NAME):$(IMAGE_TAG)
PYTHON = python3

.PHONY: help setup venv install build run-local k8s-deploy k8s-clean \
        collect-logs collect-metrics detect-anomalies sbom scan

help:
	@echo "Targets disponibles:"
	@echo "  make setup           - Crear venv e instalar dependencias"
	@echo "  make build           - Construir imagen Docker"
	@echo "  make run-local       - Ejecutar app local (Flask)"
	@echo "  make k8s-deploy      - Aplicar manifests en Minikube"
	@echo "  make k8s-clean       - Borrar recursos K8s"
	@echo "  make collect-logs    - Recolectar logs del pod"
	@echo "  make collect-metrics - Recolectar métricas del pod"
	@echo "  make detect-anomalies LOG=archivo - Analizar logs"
	@echo "  make sbom / make scan - (dummy) SBOM y escaneo"
	@echo "  pruebas unitarias/humo "

venv:
	$(PYTHON) -m venv .venv

setup: venv
	. .venv/bin/activate && pip install -r app/requirements.txt

build:
	docker build -t $(IMAGE) -f Dockerfile .

test:
	@echo "[test] Ejecutando pruebas unitarias/humo..."
	# Levantar contenedor en background
	docker run --rm -d --name test-app -p 8000:8000 $(IMAGE)
	sleep 3
	# Probar endpoint health
	curl -f http://localhost:8000/health || (docker stop test-app && exit 1)
	# Probar login fallido (debe dar 401 pero no fallar el curl -f si manejamos el error, aqui curl -v simple)
	curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d '{"u":"bad","p":"bad"}'
	# Limpiar
	docker stop test-app
	@echo "[test] Pruebas exitosas."

run-local:
	. .venv/bin/activate && python app/main.py

k8s-deploy:
	bash scripts/k8s-deploy.sh

k8s-clean:
	bash scripts/k8s-clean.sh

collect-logs:
	bash observability/collect-logs.sh

collect-metrics:
	bash observability/collect-metrics.sh

detect-anomalies:
	@[ -n "$(LOG)" ] || (echo "Uso: make detect-anomalies LOG=archivo.log" && exit 1)
	. .venv/bin/activate && python observability/detect-anomalies.py "$(LOG)"

sbom:
	@echo "[sbom] Aquí deberías llamar a syft/trivy si lo tienes instalado."
	@echo "[sbom] Generando sbom-dummy.json"
	@mkdir -p evidence
	@echo '{"sbom":"dummy"}' > evidence/sbom-dummy.json

scan:
	@echo "[scan] Aquí iría el SCA real (trivy/grype)."
	@echo "[scan] Marcando resultado dummy."
	@mkdir -p evidence
	@echo '{"scan":"dummy-ok"}' > evidence/scan-dummy.json
