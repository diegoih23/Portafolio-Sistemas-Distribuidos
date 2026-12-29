# 🚚 Práctica 6 — Monitoreo de flota con RabbitMQ

## 📌 Descripción

Un microservicio Spring Boot consume la telemetría que produce la Práctica 5 a
través de RabbitMQ, registra los datos y expone una API REST para consultar el
estado de la flota.

Esta carpeta contiene una copia de los recursos de la Práctica 5 en
`practica5/` y la implementación de esta práctica en `practica6/`.

## 📦 Requisitos

- Docker Engine y Docker Compose v2.
- Python 3.10 o superior.
- JDK 21.
- Maven 3.9 o superior.

## ▶️ Ejecución desde `Practica6/`

### 1. Instalar las dependencias del productor MQTT

```bash
cd practica5
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
cd ..
```

### 2. Iniciar Mosquitto y RabbitMQ

En la terminal donde activaste `.venv`:

```bash
docker compose -f practica5/docker-compose.yml up -d mosquitto
docker compose -f practica6/docker-compose-rabbitmq.yml up -d
```

La interfaz de RabbitMQ queda en <http://localhost:15672> con `admin` /
`admin123`, que son las credenciales del microservicio y del puente de esta
práctica.

### 3. Iniciar el microservicio

En otra terminal:

```bash
cd practica6/fleet-monitor
mvn spring-boot:run
```

El API queda en <http://localhost:8080>.

### 4. Iniciar el puente y el simulador

En dos terminales adicionales, desde `Practica6/`:

```bash
source practica5/.venv/bin/activate
python3 practica6/mqtt_rabbitmq_bridge.py
```

```bash
source practica5/.venv/bin/activate
python3 practica5/simulador_sensores.py
```

El puente de esta práctica usa `admin/admin123` y publica en el exchange
`exchange.fleet`, que es el que consume el microservicio.

## 🔌 API

```bash
curl http://localhost:8080/api/fleet/status
curl http://localhost:8080/api/fleet/vehicle/VH-001/telemetria
```

## ✅ Verificación

Comprueba que:

- Spring Boot muestra consumidores conectados y mensajes recibidos.
- La simulación publica topics `flota/#`.
- RabbitMQ contiene las colas de telemetría y notificaciones.
- Los endpoints REST devuelven JSON.

Pruebas del microservicio:

```bash
cd practica6/fleet-monitor
mvn test
```

## 🛑 Detener

Presiona `Ctrl+C` en las tres aplicaciones y, desde `Practica6/`, ejecuta:

```bash
docker compose -f practica6/docker-compose-rabbitmq.yml down
docker compose -f practica5/docker-compose.yml down
```

## 📂 Estructura

```text
Practica6/
├── practica5/                         # fuente MQTT y brokers
├── practica6/
│   ├── docker-compose-rabbitmq.yml    # compose alternativo
│   └── fleet-monitor/                 # aplicación Spring Boot
└── README.md
```
