# Tarea programada del Observatorio

Plantilla del docente · Programación Aplicada a la Inteligencia de Mercados · UIDE Loja · Semana 6.

**Qué hace:** cada día elegido, a las **08h00 de Ecuador**, un robot de GitHub consulta el tipo de cambio del dólar en la API Frankfurter (Semana 4) y agrega una fila a `datos/historial.csv`. Es el equivalente sin servidor de una tarea de Airflow.

## Pasos (todo desde el navegador)

1. Botón verde **Use this template → Create a new repository**. Nombre: `pipeline-<su-apellido>`, **Public**.
2. Abra `config.txt` → ✏️ (lápiz) → cambie `MONEDA` y `DIA` → **Commit changes**.
3. Pestaña **Actions** → si aparece un aviso, pulse **I understand my workflows, go ahead and enable them**.
4. A la izquierda, **Tarea programada del Observatorio** → **Run workflow** → **Run workflow**.
5. Espere el ✅ verde (≈ 30 s) y abra `datos/historial.csv`: debe tener una fila nueva.

| Archivo | ¿Lo edito? |
|---|---|
| `config.txt` | ✏️ Sí: moneda y día |
| `datos/historial.csv` | No: lo llena el robot |
| `scripts/tarea.py` y `.github/workflows/` | No: los preparó el docente |

Si sale ❌ rojo: entre a la ejecución, abra el paso 3 y lea el mensaje en español. Casi siempre es un error de escritura en `config.txt`.
