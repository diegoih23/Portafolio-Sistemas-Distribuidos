"""Algoritmo de Cristian: cliente para PC2 y PC3."""

import socket
import sys
import time
from datetime import datetime


SERVIDOR = ("192.168.56.1", 5000)


def hora(timestamp: float) -> str:
    return datetime.fromtimestamp(timestamp).strftime("%H:%M:%S.%f")


def poner_hora(timestamp: float) -> None:
    try:
        time.clock_settime(time.CLOCK_REALTIME, timestamp)
    except PermissionError:
        sys.exit("Falta permiso: ejecuta el script con sudo")


def pedir_hora(servidor: socket.socket) -> tuple[float, float, float]:
    t1 = time.time()
    servidor.sendto(f"HORA? T1={t1:.6f}".encode(), SERVIDOR)

    try:
        datos, _ = servidor.recvfrom(1024)
    except socket.timeout:
        sys.exit("El servidor no respondió. ¿Está encendido en la PC1?")

    t3 = time.time()
    t2 = float(datos.decode().split("=")[1])
    return t1, t2, t3


if "atrasar" in sys.argv:
    poner_hora(time.time() - 300)
    print(f"Reloj atrasado 5 minutos: {hora(time.time())}")
    sys.exit()


with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as cliente:
    cliente.settimeout(3)

    t1, t2, t3 = pedir_hora(cliente)
    rtt = t3 - t1
    delay = rtt / 2
    nuevo = t2 + delay
    poner_hora(nuevo)

    print(f"t1 (envío, reloj local)      : {hora(t1)}")
    print(f"t2 (hora del servidor)       : {hora(t2)}")
    print(f"t3 (recepción, reloj local)  : {hora(t3)}")
    print(f"RTT = t3 - t1                : {rtt * 1000:.3f} ms")
    print(f"Delay = RTT / 2              : {delay * 1000:.3f} ms")
    print(f"Hora ajustada = t2 + Delay   : {hora(nuevo)}")
    print(f"Corrección aplicada          : {nuevo - t3:+.6f} s")

    # Segunda consulta para medir la diferencia restante con el servidor.
    inicio, servidor_tiempo, fin = pedir_hora(cliente)
    diferencia = fin - (servidor_tiempo + (fin - inicio) / 2)
    print(f"Diferencia final con servidor: {diferencia * 1000:+.3f} ms")
