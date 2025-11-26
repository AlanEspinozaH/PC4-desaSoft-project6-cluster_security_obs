# Cluster Security Observability (Project 6)

Este proyecto implementa una solución de observabilidad orientada a seguridad para un clúster de Kubernetes local (Minikube). Simula un entorno "Blue Team" donde se recolectan logs estructurados y métricas para detectar anomalías de seguridad (ej. fuerza bruta, errores masivos) sin depender de proveedores cloud externos.

## 👥 Equipo
- **Estudiante A (Dev):** Lógica de aplicación, Dockerización segura, Logs JSON.
- **Estudiante B (Ops):** Infraestructura K8s, Hardening, Orquestación.
- **Estudiante C (Sec/Obs):** Scripts de recolección, Análisis de anomalías, Métricas.

## 🚀 Requisitos Previos (Base Común)
Todo el desarrollo es **100% Local** sobre Linux (WSL2 recomendado en Windows).
- **Docker Desktop** (con integración WSL2).
- **Python 3.12+**
- **Minikube** (`minikube start --driver=docker`)
- **Kubectl**
- **Make**

## 📂 Estructura del Proyecto
```text
cluster-security-observability/
├── app/              # Código fuente Python (Flask)
├── k8s/              # Manifiestos de Kubernetes (Deployment, Service)
├── observability/    # Scripts de Blue Team (Logs, Metrics, Anomalies)
├── scripts/          # Helpers de Bash (Deploy, Clean)
├── docs/             # Documentación (Vision, Metrics, Risk Register)
└── Makefile          # Punto de entrada para comandos

## 🛠️ Comandos principales (Makefile)

El proyecto usa `make` para estandarizar las tareas más comunes.

### 🔧 Inicio rápido

Preparar entorno Python local:

```bash
make setup
```

Construir imagen Docker:

```bash
make build
```

> Nota: la imagen se etiqueta como `cluster-observability-app:dev`.

Ejecutar tests/linter (local):

```bash
make test
```

### ☸️ Despliegue en Kubernetes

Asegúrate de tener Minikube corriendo:

```bash
minikube start --driver=docker
```

Desplegar la aplicación:

```bash
make k8s-deploy
```

Verificar estado de los pods:

```bash
kubectl get pods
```

Limpiar recursos de Kubernetes:

```bash
make k8s-clean
```

### 👁️ Herramientas de observabilidad (Blue Team)

Recolectar logs:

```bash
make collect-logs
```

Los archivos se guardan en `observability/logs/`.

Recolectar métricas:

```bash
make collect-metrics
```

Los archivos se guardan en `observability/metrics/`.

Analizar anomalías:

```bash
make detect-anomalies LOG=<ruta_del_log>
```

> Ejemplo: `make detect-anomalies LOG=observability/logs/app-logs-20251125-120000.log`

## 📜 Documentación

Revisar la carpeta `docs/` para:

* `vision.md`: Objetivos y alcance del proyecto.
* `metrics.md`: Reporte de métricas por sprint.
* `risk-register.md`: Registro de riesgos y mitigaciones.

---

## ⚙️ Guía de Instalación y Configuración

> **Nota Importante:** Todos los comandos deben ejecutarse dentro de la terminal de **WSL2 (Ubuntu)**, no en PowerShell ni CMD de Windows.

### 1. Herramientas Base
Asegúrate de tener instalados los paquetes básicos de desarrollo y Python 3.12+:

```bash
sudo apt update
sudo apt install -y make git curl wget python3 python3-venv python3-pip
````

### 2\. Instalación de Herramientas Kubernetes

Cada integrante debe instalar estas herramientas para poder desplegar y monitorear el clúster localmente.

#### A. Instalar Kubectl (Cliente K8s)

Es la herramienta de línea de comandos para controlar el clúster.

```bash
# 1. Descargar el binario
curl -LO "https://storage.googleapis.com/kubernetes-release/release/$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)/bin/linux/amd64/kubectl"

# 2. Dar permisos y mover al path
chmod +x kubectl
sudo mv kubectl /usr/local/bin/

# 3. Verificar instalación
kubectl version --client
```

#### B. Instalar Minikube (Clúster Local)

Crea un nodo de Kubernetes dentro de un contenedor Docker.

```bash
# 1. Descargar e instalar
curl -LO [https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64](https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64)
sudo install minikube-linux-amd64 /usr/local/bin/minikube
rm minikube-linux-amd64

# 2. Iniciar el clúster (requiere Docker Desktop corriendo en Windows)
minikube start --driver=docker

# 3. Verificar (debe salir "Ready")
kubectl get nodes
```

-----

## 🚀 Cómo Ejecutar el Proyecto

El proyecto utiliza un `Makefile` para automatizar las tareas repetitivas. Sigue este orden:

### Paso 1: Preparación del Entorno

Crea el entorno virtual de Python e instala las librerías necesarias.

```bash
make setup
```

### Paso 2: Construcción de la Imagen

Construye la imagen Docker de la aplicación (taggeada como `cluster-observability-app:dev`).

```bash
make build
```

### Paso 3: Despliegue en Kubernetes

Asegúrate de que Minikube esté activo (`minikube status`) y despliega los manifiestos.

```bash
make k8s-deploy
```

### Paso 4: Verificación y Uso

Verifica que los pods estén corriendo:

```bash
kubectl get pods
```

Para probar la observabilidad (Blue Team), utiliza los scripts dedicados:

```bash
make collect-logs       # Guarda logs en observability/logs/
make collect-metrics    # Guarda métricas en observability/metrics/
```

### Limpieza

Para borrar todos los recursos del clúster:

```bash
make k8s-clean
```