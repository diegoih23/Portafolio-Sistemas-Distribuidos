# Práctica 5 — Recursos MQTT y RabbitMQ

Esta copia de la Práctica 5 se utiliza como fuente de telemetría para la
Práctica 6. El simulador publica en `flota/<vehículo>/<sensor>`, el suscriptor
guarda los mensajes en SQLite y el puente reenvía GPS y alertas a RabbitMQ.

## ▶️ Ejecución

Desde esta carpeta:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
docker compose up -d
```

En tres terminales, con el entorno virtual activado:

```bash
python3 suscriptor.py
python3 mqtt_rabbitmq_bridge.py
python3 simulador_sensores.py
```

RabbitMQ Management está disponible en <http://localhost:15672> con
`guest` / `guest`. Las alertas se generan cuando la temperatura supera `4 °C`
o el combustible baja de `20 %`.

## 🔎 Verificación

```bash
docker exec -it mosquitto_broker mosquitto_sub -t 'flota/#' -v
python3 -c "import sqlite3; c=sqlite3.connect('telemetria.db'); print(list(c.execute('SELECT * FROM temp_data ORDER BY id DESC LIMIT 5')))"
```

## 🛑 Detener

Presiona `Ctrl+C` en los scripts y ejecuta:

```bash
docker compose down
```
