# 📡 Práctica 5 — MQTT, SQLite y RabbitMQ

## 📌 Descripción

Se simula una flota de tres vehículos. El simulador publica GPS, temperatura y
combustible por MQTT; el suscriptor guarda los datos en SQLite y el puente
reenvía a RabbitMQ el GPS y las alertas relevantes.

```text
simulador → Mosquitto/MQTT → suscriptor → telemetria.db
                         └→ puente → RabbitMQ
```

Vehículos: `VH-001`, `VH-002` y `VH-003`.

## 📦 Requisitos

- Docker Engine y Docker Compose v2.
- Python 3.10 o superior.

## ⚙️ Instalación

Desde `Practica5/`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## ▶️ Ejecución

Abre cuatro terminales. En las terminales de Python activa `.venv` y usa
`Practica5/` como directorio actual.

**Terminal 1 — brokers**

```bash
docker compose up -d
```

**Terminal 2 — suscriptor y SQLite**

```bash
python3 suscriptor.py
```

**Terminal 3 — puente MQTT → RabbitMQ**

```bash
python3 mqtt_rabbitmq_bridge.py
```

**Terminal 4 — simulador**

```bash
python3 simulador_sensores.py
```

## 🔎 Verificación

Mosquitto publica en `flota/<vehículo>/<sensor>`:

```bash
docker exec -it mosquitto_broker mosquitto_sub -t 'flota/#' -v
```

Consulta SQLite desde otra terminal en `Practica5/`:

```bash
python3 -c "import sqlite3; c=sqlite3.connect('telemetria.db'); print(list(c.execute('SELECT * FROM temp_data ORDER BY id DESC LIMIT 5')))"
```

RabbitMQ Management: <http://localhost:15672> (`guest` / `guest`).

El suscriptor alerta cuando la temperatura es mayor que `4 °C` o el combustible
es menor que `20 %`. El puente crea estas colas:

- `cola.gps.telemetria`
- `cola.alertas.temperatura`
- `cola.combustible.nivel`

## 🛑 Detener y limpiar

Presiona `Ctrl+C` en los tres scripts y ejecuta:

```bash
docker compose down
```

Para borrar también `telemetria.db`, hazlo manualmente:

```bash
rm -f telemetria.db
```

## 📂 Estructura

| Archivo | Función |
|---|---|
| `docker-compose.yml` | Mosquitto y RabbitMQ |
| `simulador_sensores.py` | Publica la telemetría |
| `suscriptor.py` | Persiste datos y muestra alertas |
| `mqtt_rabbitmq_bridge.py` | Reenvía mensajes seleccionados |
| `requirements.txt` | `paho-mqtt` y `pika` |
