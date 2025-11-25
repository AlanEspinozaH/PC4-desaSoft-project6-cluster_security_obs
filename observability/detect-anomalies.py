import json
import sys
from collections import Counter

def load_logs(path):
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                # si no es JSON, lo ignoramos
                continue

def main():
    if len(sys.argv) < 2:
        print("Uso: detect-anomalies.py <archivo_logs.jsonl>", file=sys.stderr)
        sys.exit(1)

    path = sys.argv[1]
    failed_logins_by_ip = Counter()
    http_errors = Counter()  # (status_code -> count)

    for entry in load_logs(path):
        status = entry.get("status") or entry.get("status_code")
        msg = entry.get("message", "")
        ip = entry.get("remote_addr", "unknown")

        # Cuenta errores HTTP
        try:
            status_int = int(status)
        except (TypeError, ValueError):
            status_int = None

        if status_int and status_int >= 400:
            http_errors[status_int] += 1

        # Detecta intentos de login fallidos
        if msg == "login-attempt" and entry.get("success") is False:
            failed_logins_by_ip[ip] += 1

    print("=== Resumen de errores HTTP ===")
    for status, count in sorted(http_errors.items()):
        print(f"Status {status}: {count} veces")

    print("\n=== IPs con muchos logins fallidos (>=5) ===")
    for ip, count in failed_logins_by_ip.items():
        if count >= 5:
            print(f"IP sospechosa {ip} con {count} intentos fallidos")

if __name__ == "__main__":
    main()
