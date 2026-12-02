# Tarea programada del Observatorio (Semana 6). No necesita editar este archivo.
# Lee config.txt, consulta la API Frankfurter (S4) y agrega una fila a datos/historial.csv.
import csv, json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone

DIAS = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
MONEDAS = {"PEN", "COP", "EUR", "MXN", "CLP", "GBP", "CNY"}

# 1. Leer la configuración (lo único que edita el estudiante)
config = {}
for linea in open("config.txt", encoding="utf-8"):
    linea = linea.strip()
    if linea and not linea.startswith("#") and "=" in linea:
        k, v = linea.split("=", 1)
        config[k.strip().upper()] = v.strip()
moneda = config.get("MONEDA", "").upper()
dia = config.get("DIA", "").lower()
if moneda not in MONEDAS:
    sys.exit(f"❌ MONEDA='{moneda}' no es válida en config.txt. Use una de: {', '.join(sorted(MONEDAS))}")
if dia not in DIAS + ["todos"]:
    sys.exit(f"❌ DIA='{dia}' no es válido en config.txt. Use: {', '.join(DIAS)} o todos")

# 2. ¿Toca hoy? (hora de Ecuador = UTC-5). Si alguien pulsó "Run workflow", siempre corre.
ahora_ec = datetime.now(timezone.utc) - timedelta(hours=5)
manual = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"
hoy = DIAS[ahora_ec.weekday()]
if not manual and dia != "todos" and dia != hoy:
    print(f"⏭️ Hoy es {hoy} y la tarea está programada para {dia}: no se consulta nada.")
    sys.exit(0)

# 3. Consultar la API (el "mesero")
url = f"https://api.frankfurter.dev/v2/rates?base=USD&quotes={moneda}"
print(f"Consultando: {url}")
with urllib.request.urlopen(url, timeout=20) as r:
    print(f"Código de estado: {r.status}")
    respuesta = json.loads(r.read())
if not respuesta:                                     # error silencioso: 200 pero sin datos
    sys.exit("❌ La API respondió sin datos (error silencioso). No se guarda nada.")
ficha = respuesta[0]

# 4. Guardar una fila nueva en el almacén
os.makedirs("datos", exist_ok=True)
ruta = "datos/historial.csv"
nuevo = not os.path.exists(ruta) or os.path.getsize(ruta) == 0
with open(ruta, "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if nuevo:
        w.writerow(["ejecutado_ecuador", "tipo_ejecucion", "fecha_dato", "base", "moneda", "tasa"])
    w.writerow([ahora_ec.strftime("%Y-%m-%d %H:%M"), "manual" if manual else "programada",
                ficha["date"], ficha["base"], ficha["quote"], ficha["rate"]])
print(f"✅ Fila guardada: 1 USD = {ficha['rate']} {ficha['quote']} (dato del {ficha['date']})")
