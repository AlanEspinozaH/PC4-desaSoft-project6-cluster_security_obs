import logging
import json
import sys
import time
from flask import Flask, request, jsonify, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

# Configurar logger para que solo escriba JSON en stdout
class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "message": record.getMessage(),
            "logger": record.name
        }
        # Si hay datos extra (como ip o user), agregarlos
        if hasattr(record, 'custom_data'):
            log_record.update(record.custom_data)
        return json.dumps(log_record)

# Configuración inicial del log
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
logger = logging.getLogger("security-logger")
logger.setLevel(logging.INFO)
logger.addHandler(handler)
# Evitar que Flask use su logger por defecto duplicado
logging.getLogger('werkzeug').setLevel(logging.ERROR) 

app = Flask(__name__)

# --- MÉTRICAS PROMETHEUS ---
HTTP_REQUESTS = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint'])
FAILED_LOGINS = Counter('failed_login_total', 'Total failed login attempts', ['ip', 'username'])

@app.before_request
def before_request():
    request.start_time = time.time()

@app.after_request
def after_request(response):
    # Loguear cada petición en JSON
    duration = time.time() - request.start_time
    log_data = {
        "event": "http_request",
        "method": request.method,
        "path": request.path,
        "status": response.status_code,
        "ip": request.remote_addr,
        "duration": round(duration, 4)
    }
    
    # Actualizar métrica general
    HTTP_REQUESTS.labels(method=request.method, endpoint=request.path).inc()
    
    # Usar 'extra' para pasar el dict al JsonFormatter
    logger.info("Request processed", extra={'custom_data': log_data})
    return response

@app.route('/health')
def health():
    return jsonify({"status": "ok", "component": "observability-app"})

@app.route('/login', methods=['POST'])
def login():
    data = request.json or {}
    username = data.get("username", "anonymous")
    password = data.get("password", "")
    ip = request.remote_addr

    # Simulación simple: solo "admin/securepass" entra
    if username == "admin" and password == "securepass":
        logger.info("Login successful", extra={'custom_data': {
            "event": "login_success", "user": username, "ip": ip
        }})
        return jsonify({"msg": "Welcome admin"}), 200
    else:
        # Aumentar contador de fallos (Alerta de Seguridad)
        FAILED_LOGINS.labels(ip=ip, username=username).inc()
        logger.warning("Login failed", extra={'custom_data': {
            "event": "login_failed", "user": username, "ip": ip
        }})
        return jsonify({"error": "Invalid credentials"}), 401

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    # Ejecutar en puerto 8000
    app.run(host='0.0.0.0', port=8000)