# 🧠 Práctica 4 — IPC, sockets TCP y asignación de pedidos

## 📌 Descripción

La práctica combina comunicación entre procesos con `multiprocessing.Queue` y
comunicación TCP entre un gateway y dos workers:

```text
productor → Queue IPC → procesador → main → gateway:6000
                                             ├── worker:7001
                                             └── worker:7002
```

El gateway intenta usar Ollama para elegir el worker y, si no está disponible,
usa una regla determinista basada en distancia y carga.

## 📦 Requisitos

- Python 3.10 o superior.
- La dependencia `requests`.
- Ollama es opcional. Sin Ollama se usa el modo de respaldo.

## ⚙️ Instalación

Desde `Practica4/`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install requests
```

En Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install requests
```

## ▶️ Ejecución local

Activa el entorno virtual y abre cuatro terminales, todas ubicadas en
`Practica4/`.

**Terminal 1 — worker 7001**

```bash
python3 worker.py 7001
```

**Terminal 2 — worker 7002**

```bash
python3 worker.py 7002
```

**Terminal 3 — gateway**

```bash
python3 gateway-system/gateway.py
```

**Terminal 4 — productor, procesador y cliente TCP**

```bash
USE_OLLAMA=0 python3 main.py
```

Se deben observar pedidos en `main`, el gateway y al menos uno de los workers.
Detén los procesos con `Ctrl+C`.

## 🤖 Ejecución con Ollama (opcional)

Con Ollama instalado y un modelo disponible:

```bash
ollama serve
ollama pull codegeex4
OLLAMA_MODEL=codegeex4 python3 main.py
```

El gateway escucha en el puerto `6000`. Los workers predeterminados son
`127.0.0.1:7001` y `127.0.0.1:7002`.

## 🌐 Workers en otros equipos

En el equipo donde se ejecuta el gateway:

```bash
WORKERS=192.168.1.20:7001,192.168.1.21:7002 python3 gateway-system/gateway.py
```

En el equipo de `main`, si el gateway es remoto:

```bash
GATEWAY_HOST=192.168.1.10 GATEWAY_PORT=6000 USE_OLLAMA=0 python3 main.py
```

Los puertos TCP deben estar permitidos por el firewall.

## 📂 Componentes

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Inicia los procesos IPC y envía pedidos al gateway |
| `cliente_system/ipc_system/controls/productor.py` | Genera pedidos |
| `cliente_system/ipc_system/controls/procesador.py` | Procesa la cola IPC |
| `gateway-system/gateway.py` | Selecciona y contacta un worker |
| `worker.py` | Atiende pedidos TCP |
| `agente_ia.py` | Ollama y respaldo determinista |

## ✅ Resultado esperado

Cada pedido debe terminar con una respuesta `ok` en el worker seleccionado. Si
Ollama no responde, el gateway muestra que utiliza `reglas-fijas`; esto no es un
error.
