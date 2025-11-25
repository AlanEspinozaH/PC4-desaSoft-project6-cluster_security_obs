# Definition of Done

Un ítem se considera **Done** cuando:

- El código pasa los tests básicos (si los hubiera) y se ejecuta sin errores.
- Se puede reproducir con `make build`, `make k8s-deploy`, `make collect-logs`.
- Los cambios relevantes están documentados en README y en docs/metrics.md.
- No se han introducido secretos en el repositorio (.env, credenciales, etc.).
- Se han generado evidencias mínimas de seguridad (SBOM/scan dummy).
