# 💬 Práctica 11 — SyncChat distribuido

## 📌 Descripción

SyncChat es una aplicación de mensajería basada en microservicios. Integra
React, un API Gateway, servicios Spring Boot, PostgreSQL, RabbitMQ y
WebSockets. Incluye además un escenario opcional de elección de coordinador
con Bully.

```text
Frontend → Gateway → autenticación
                  → conversaciones
                  → mensajes → RabbitMQ → tiempo real → WebSocket
                  → PostgreSQL independiente por servicio
```

## 📦 Requisitos

- Docker Engine.
- Docker Compose v2.
- Al menos 4 GB de memoria disponible.
- Git.

Node.js, npm, JDK y Maven solo son necesarios para ejecutar componentes fuera
de Docker.

```bash
docker --version
docker compose version
```

## ⚙️ Configuración obligatoria

Desde `Practica11/SyncChat-/` crea `.env` a partir de `.env.example`:

```bash
cd Practica11/SyncChat-
cp .env.example .env
```

Añade al archivo `.env` el secreto JWT y el token interno:

```env
JWT_SECRET=cambia-este-secreto
AUTH_DIRECTORY_TOKEN=cambia-este-token
```

El resto de variables ya tiene valores en `.env.example`. No publiques
credenciales reales.

## ▶️ Ejecución con Docker

Desde `Practica11/SyncChat-/`:

```bash
docker compose --env-file .env -f backend/infraestructura/docker-compose.yml up -d --build
```

Accesos predeterminados:

| Recurso | URL |
|---|---|
| Aplicación web | <http://localhost:3000> |
| API Gateway | <http://localhost:8080> |
| RabbitMQ Management | <http://localhost:15672> |

Los servicios internos usan los puertos `8081`, `8082`, `8084` y `8085`.

## ✅ Verificación

Desde `Practica11/SyncChat-/`:

```bash
docker compose --env-file .env -f backend/infraestructura/docker-compose.yml ps
curl http://localhost:8080/actuator/health
curl http://localhost:8082/actuator/health
curl http://localhost:8084/actuator/health
curl http://localhost:8085/actuator/health
```

La prueba funcional consiste en abrir la aplicación, registrar dos usuarios,
iniciar sesión, crear o aceptar una conversación y enviar un mensaje. Para
revisar el flujo distribuido:

```bash
docker compose --env-file .env -f backend/infraestructura/docker-compose.yml logs -f gateway servicio-mensajes servicio-tiempo-real
```

## 🗳️ Escenario opcional de consenso

Activa los cuatro nodos Bully:

```bash
docker compose --env-file .env -f backend/infraestructura/docker-compose.yml \
  --profile consenso up -d --build \
  consenso-nodo1 consenso-nodo2 consenso-nodo3 consenso-nodo4
```

Consulta sus logs:

```bash
docker compose --env-file .env -f backend/infraestructura/docker-compose.yml \
  --profile consenso logs -f consenso-nodo1 consenso-nodo2 consenso-nodo3 consenso-nodo4
```

Pruebas de las partes 3 y 4:

```bash
CONSENSO_MODE=part3 docker compose --env-file .env -f backend/infraestructura/docker-compose.yml \
  --profile consenso up -d --build --force-recreate consenso-nodo1 consenso-nodo2 consenso-nodo3 consenso-nodo4

CONSENSO_MODE=part4 CONSENSO_F=0 docker compose --env-file .env -f backend/infraestructura/docker-compose.yml \
  --profile consenso up -d --build --force-recreate consenso-nodo1 consenso-nodo2 consenso-nodo3 consenso-nodo4
```

Repite el último comando con `CONSENSO_F=1` y `CONSENSO_F=2`.

## 🧪 Pruebas fuera de Docker (opcionales)

Frontend:

```bash
cd Practica11/SyncChat-/frontend
npm ci
npm test
npm run build
```

Cada microservicio puede probarse con Maven desde su propia carpeta; si no
existe `mvnw`, usa `mvn test`.

## 🛑 Detener

Desde `Practica11/SyncChat-/`:

```bash
docker compose --env-file .env -f backend/infraestructura/docker-compose.yml down
```

Para eliminar también los datos persistidos:

```bash
docker compose --env-file .env -f backend/infraestructura/docker-compose.yml down -v
```

## 📂 Estructura

```text
SyncChat-/
├── backend/
│   ├── gateway/
│   ├── microservicios/
│   ├── base-datos/
│   └── infraestructura/docker-compose.yml
├── frontend/
├── .env.example
└── arquitextura.xmml
```
