# Visión – Cluster Security Observability

## Contexto
El equipo actúa como un **Blue Team** que necesita observar la seguridad de un clúster Kubernetes local sin presupuesto para herramientas externas (Datadog/Splunk), detectando errores HTTP y patrones de login sospechosos en tiempo real.

## Problema que resuelve
- Falta de visibilidad sobre intentos de acceso fallidos (Fuerza Bruta) y errores 5xx dentro del clúster.
- No existe un procedimiento estandarizado ("Guardia") para investigar incidentes de seguridad en el entorno de desarrollo.

## Alcance
- **Aplicación:** Python containerizada (Flask) desplegada en Minikube con logs estructurados (JSON).
- **Infraestructura:** Despliegue seguro con `SecurityContext` y límites de recursos.
- **Herramientas:** Scripts de automatización (`make`) para recolección de logs y métricas.
- **Seguridad:** Script `detect-anomalies.py` para análisis de amenazas basado en reglas.

## Objetivos técnicos y de aprendizaje
- Practicar observabilidad "Local-First" orientada a seguridad en Kubernetes.
- Implementar logs estructurados para facilitar la ingestión de datos sin herramientas pesadas.
- Reforzar buenas prácticas DevSecOps: Contenedores sin root y automatización con Makefiles.
