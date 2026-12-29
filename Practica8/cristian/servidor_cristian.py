"""Algoritmo de Cristian: servidor de tiempo (PC1)."""

import socket
import time
from datetime import datetime


PUERTO = 5000


def hora(timestamp: float) -> str:
    return datetime.fromtimestamp(timestamp).strftime("%H:%M:%S.%f")


with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as servidor:
    servidor.bind(("0.0.0.0", PUERTO))
    print(
        f"Servidor de tiempo escuchando en UDP {PUERTO} "
        "(Ctrl+C para salir)",
        flush=True,
    )

    try:
        while True:
            datos, cliente = servidor.recvfrom(1024)
            t2 = time.time()
            servidor.sendto(f"T2={t2:.6f}".encode(), cliente)
            print(
                f"{cliente[0]} pidió la hora -> t2 = {hora(t2)}",
                flush=True,
            )
    except KeyboardInterrupt:
        print("\nServidor detenido")
