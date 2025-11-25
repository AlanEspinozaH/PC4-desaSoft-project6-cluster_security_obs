import json
import os
import time
from flask import Flask, request, jsonify, Response
from prometheus_client import Counter, generate_latest, CollectorRegistry, CONTENT_TYPE_LATEST

app = Flask(__name__)

# === Métricas ===
registry = CollectorRegistry()
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"],
    registry=registry,
)
FAILED_LOGINS = Counter(
    "failed_login_total",
    "Número de logins fallidos",
    ["username", "ip"],
    registry=registry,
)

def log_json(message: str, **extra):
    """Log estructurado en JSON a stdout (lo recoge kubectl logs)."""
    log = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "message": message,
        "remote_addr": request.headers.get("X-Forwarded-For", request.remote_addr),
        "method": request.method,
        "path": request.path,
    }
    log.update(extra)
    print(json.dumps(log), flush=True)


@app.route("/health", methods=["GET"])
def health():
    status_code = 200
    REQUEST_COUNT.labels(request.method, "/health", status_code).inc()
    log_json("health-check", status=status_code)
    return jsonify({"status": "ok"}), status_code


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username", "unknown")
    password = data.get("password", "")

    # login muy simplón solo para generar errores 401/200
    if username == "admin" and password == "admin":
        status_code = 200
        success = True
    else:
        status_code = 401
        success = False
        FAILED_LOGINS.labels(username=username, ip=request.remote_addr).inc()

    REQUEST_COUNT.labels(request.method, "/login", status_code).inc()
    log_json(
        "login-attempt",
        username=username,
        success=success,
        status=status_code,
    )
    body = {"success": success}
    return jsonify(body), status_code


@app.route("/metrics", methods=["GET"])
def metrics():
    # Exporta métricas estilo Prometheus
    output = generate_latest(registry)
    return Response(output, mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
