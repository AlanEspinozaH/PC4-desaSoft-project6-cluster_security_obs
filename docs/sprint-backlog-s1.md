# Sprint Backlog – Sprint 1 (Infraestructura y Logging)

## Historia S1-H1 – App básica con logs JSON
- **Descripción:** Como desarrollador, quiero que la app emita logs en formato JSON a stdout para facilitar su análisis automatizado.
- **Criterios de aceptación:**
  - Endpoints `/health` y `/login` responden correctamente.
  - Los logs de acceso y error se imprimen en JSON (con campos timestamp, level, event, ip).
  - Dockerfile multi-stage funcional y optimizado.
- **Responsable:** Espinoza Huaman Jose Alan

## Historia S1-H2 – Despliegue K8s Base
- **Descripción:** Como ingeniero de plataforma, quiero desplegar la app en Minikube para simular un entorno productivo.
- **Criterios de aceptación:**
  - `make k8s-deploy` despliega Deployment y Service sin errores.
  - El pod se mantiene en estado `Running`.
  - El servicio es accesible internamente o vía port-forward.
- **Responsable:** Estacio Sanchez Rodolfo

## Historia S1-H3 – Recolección de Logs
- **Descripción:** Como analista de seguridad, quiero un script para extraer los logs del clúster bajo demanda.
- **Criterios de aceptación:**
  - Script `observability/collect-logs.sh` funcional.
  - Los logs se guardan con timestamp en `observability/logs/`.
- **Responsable:** Turpo Junior
