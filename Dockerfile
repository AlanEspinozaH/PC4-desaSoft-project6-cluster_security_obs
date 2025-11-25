# Etapa de construcción (Builder)
FROM python:3.12-slim as builder

WORKDIR /app
COPY app/requirements.txt .
# Instalar dependencias en una carpeta local
RUN pip install --no-cache-dir --target=/app/deps -r requirements.txt

# Etapa final (Runtime)
FROM python:3.12-slim

# Crear usuario no privilegiado
RUN useradd -m -u 1000 appuser

WORKDIR /app
# Copiar dependencias del builder
COPY --from=builder /app/deps /app/deps
# Copiar código fuente
COPY app/ .

# Configurar PYTHONPATH para encontrar las librerías
ENV PYTHONPATH="/app/deps"
ENV PORT=8000

# Cambiar al usuario no root
USER 1000

# Comando de ejecución
CMD ["python", "main.py"]