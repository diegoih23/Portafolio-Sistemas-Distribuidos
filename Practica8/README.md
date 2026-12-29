# ⏱️ Práctica 8 — Sincronización de relojes en sistemas distribuidos

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![UDP](https://img.shields.io/badge/Red-UDP-0891B2?style=for-the-badge)
![Wireshark](https://img.shields.io/badge/An%C3%A1lisis-Wireshark-1677BE?style=for-the-badge)
![VirtualBox](https://img.shields.io/badge/Entorno-VirtualBox-183A61?style=for-the-badge)

</div>

## 📌 Presentación

Esta práctica implementa y compara cuatro mecanismos fundamentales de
sincronización en sistemas distribuidos:

- **Cristian:** sincronización de relojes físicos mediante un servidor de
  tiempo.
- **Berkeley:** sincronización democrática basada en el promedio de los relojes.
- **Lamport:** orden lógico de eventos mediante contadores escalares.
- **Vectores de tiempo:** detección de causalidad y concurrencia entre eventos.

Además de observar la salida de los programas, se analiza el tráfico UDP y el
RTT con Wireshark.

## 🎯 Objetivos

- Comprender el problema de sincronizar relojes distribuidos.
- Medir la latencia de red con `RTT = t3 − t1`.
- Implementar sincronización física y lógica con Python.
- Diferenciar orden causal de eventos concurrentes.
- Relacionar los resultados de consola con las capturas de red.

## 🧱 Arquitectura de la prueba

La implementación está preparada para tres nodos dentro de la red Host-Only de
VirtualBox:

| Nodo | Dirección configurada en los scripts | Función |
|---|---|---|
| PC1 | `192.168.56.1` | Servidor/coordinador |
| VM1 | `192.168.56.11` | Nodo participante |
| VM2 | `192.168.56.12` | Nodo participante |

> Si VirtualBox asigna otras direcciones, actualiza el diccionario `NODOS` de
> `lamport/nodo_lamport.py` y `vectores/nodo_vectores.py`, además de
> `SERVIDOR` en `cristian/cliente_cristian.py` y `ESCLAVOS` en
> `berkeley/coordinador_berkeley.py`.

## 📦 Requisitos

- Python 3.x en cada equipo o máquina virtual.
- Oracle VirtualBox.
- Tres nodos con conectividad en la misma red Host-Only.
- Wireshark.
- Permisos de administrador únicamente para cambiar el reloj real.

Verifica Python:

```bash
python3 --version
```

Comprueba la conectividad antes de iniciar cualquier algoritmo:

```bash
ping -c 4 192.168.56.11
ping -c 4 192.168.56.12
```

En Windows usa `ping 192.168.56.11` y `ping 192.168.56.12`.

## 🔐 Preparación segura del entorno

Cristian y Berkeley pueden modificar el reloj del sistema. La opción
`atrasar` del cliente de Cristian y el esclavo de Berkeley requieren
`sudo`. Para no alterar el reloj del equipo anfitrión, se recomienda ejecutar
estas pruebas dentro de máquinas virtuales y realizar una instantánea antes.

> No ejecutes scripts que cambian la hora en un equipo de producción.

## 🕰️ 1. Algoritmo de Cristian

PC1 funciona como servidor UTC en el puerto UDP `5000`.

### Servidor — PC1

Desde `Practica8/`:

```bash
python3 cristian/servidor_cristian.py
```

### Cliente — VM1 y VM2

En cada máquina virtual:

```bash
sudo python3 cristian/cliente_cristian.py atrasar
sudo python3 cristian/cliente_cristian.py
```

El cliente muestra `t1`, `t2`, `t3`, el RTT, el retraso estimado y la
corrección aplicada:

```text
RTT = t3 - t1
Delay = RTT / 2
Hora ajustada = t2 + Delay
```

### Verificación

Comprueba que la diferencia final con el servidor se reduzca y captura el
intercambio UDP en Wireshark con:

```text
udp.port == 5000
```

## ⚖️ 2. Algoritmo de Berkeley

PC1 calcula el promedio de los relojes y envía ajustes a VM1 y VM2 mediante UDP
en el puerto `5001`. El reloj de PC1 se simula con `ajuste_pc1`, por lo que el
coordinador no modifica físicamente su hora.

### Esclavos — VM1 y VM2

Ejecuta un desfase distinto en cada nodo:

```bash
sudo python3 berkeley/esclavo_berkeley.py 120
sudo python3 berkeley/esclavo_berkeley.py -180
```

### Coordinador — PC1

Cuando ambos esclavos estén esperando:

```bash
python3 berkeley/coordinador_berkeley.py
```

### Verificación

La salida debe mostrar el promedio, el ajuste enviado a cada esclavo y una
verificación posterior. En Wireshark:

```text
udp.port == 5001
```

## 🧮 3. Relojes lógicos de Lamport

Cada nodo escucha mensajes UDP en el puerto `5002` y guarda su actividad en
`lamport_pc<id>.log`.

En PC1, VM1 y VM2 abre una terminal y ejecuta:

```bash
python3 lamport/nodo_lamport.py 1
python3 lamport/nodo_lamport.py 2
python3 lamport/nodo_lamport.py 3
```

En cada consola escribe mensajes con el formato:

```text
destino mensaje
```

Ejemplo:

```text
2 mensaje desde PC1
3 evento desde PC1
salir
```

Al enviar, el nodo incrementa su contador. Al recibir, aplica:

```text
Lnuevo = max(Llocal, Lrecibido) + 1
```

Filtro de Wireshark:

```text
udp.port == 5002
```

## 🧬 4. Vectores de tiempo

Los nodos utilizan vectores de tres posiciones y se comunican por UDP en el
puerto `5003`. Los registros se guardan en `vectores_pc<id>.log`.

Inicia un nodo en cada equipo:

```bash
python3 vectores/nodo_vectores.py 1
python3 vectores/nodo_vectores.py 2
python3 vectores/nodo_vectores.py 3
```

Comandos disponibles:

```text
destino mensaje
local
salir
```

Escenario recomendado:

1. Desde VM1 envía un mensaje a VM2.
2. Desde PC1 envía otro mensaje a VM2.
3. Observa los vectores con los que VM2 recibe ambos mensajes.
4. Identifica cuándo dos eventos son **concurrentes**.

Dos vectores son concurrentes cuando ninguno domina al otro componente a
componente. Filtro de Wireshark:

```text
udp.port == 5003
```

## 📊 Evidencias recomendadas

Conserva capturas de:

1. `ping` entre los tres nodos.
2. Interfaces y direcciones de la red Host-Only.
3. Servidor y clientes de Cristian con RTT y corrección.
4. Promedio y ajustes del algoritmo de Berkeley.
5. Mensajes Lamport y actualización de contadores.
6. Vectores recibidos y eventos concurrentes.
7. Capturas Wireshark filtradas por los puertos `5000`, `5001`, `5002` y `5003`.
8. Archivos `.log` generados por Lamport y vectores.

## 🧯 Solución de problemas

| Síntoma | Revisión |
|---|---|
| `timeout` en Cristian o Berkeley | Verifica el proceso servidor, la IP y el firewall UDP. |
| No llegan mensajes Lamport/Vectores | Confirma las IP del diccionario `NODOS`. |
| `PermissionError` al ajustar la hora | Ejecuta con `sudo` dentro de una VM. |
| Berkeley indica que un esclavo no responde | Inicia primero ambos esclavos y luego el coordinador. |
| Wireshark no muestra paquetes | Selecciona la interfaz Host-Only correcta. |

## 📂 Estructura

```text
Practica8/
├── README.md
├── Ape8_Juan_Veintimilla-2.pdf
├── cristian/
│   ├── servidor_cristian.py
│   └── cliente_cristian.py
├── berkeley/
│   ├── coordinador_berkeley.py
│   └── esclavo_berkeley.py
├── lamport/
│   ├── nodo_lamport.py
│   ├── *.log
│   └── *.pcap
├── vectores/
│   ├── nodo_vectores.py
│   ├── *.log
│   └── *.pcap
└── latencia/
    └── latencia.pcap
```

## 📄 Informe

El informe técnico entregado se encuentra en:

[`Ape8_Juan_Veintimilla-2.pdf`](./Ape8_Juan_Veintimilla-2.pdf)
