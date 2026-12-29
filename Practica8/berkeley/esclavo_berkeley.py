"""Berkeley: esclavo. Uso: sudo python3 esclavo_berkeley.py 300"""
import socket
import sys
import time
from datetime import datetime

PUERTO = 5001


def hora(t):
    return datetime.fromtimestamp(t).strftime("%H:%M:%S.%f")


def mover_reloj(segundos):
    try:
        time.clock_settime(time.CLOCK_REALTIME, time.time() + segundos)
    except PermissionError:
        sys.exit("Falta permiso: ejecuta el script con sudo")


desfase = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
mover_reloj(desfase)
print(f"Reloj desincronizado {desfase:+.0f} s: {hora(time.time())}")

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind(("0.0.0.0", PUERTO))
    print(f"Esperando al coordinador en UDP {PUERTO} (Ctrl+C para salir)")
    try:
        while True:
            datos, coordinador = s.recvfrom(1024)
            mensaje = datos.decode()
            if mensaje == "HORA?":
                s.sendto(f"HORA={time.time():.6f}".encode(), coordinador)
            elif mensaje.startswith("AJUSTA="):
                ajuste = float(mensaje.split("=")[1])
                antes = time.time()
                mover_reloj(ajuste)
                s.sendto(b"OK", coordinador)
                print(f"Antes: {hora(antes)} | ajuste {ajuste:+.6f} s | ahora: {hora(time.time())}")
    except KeyboardInterrupt:
        print("\nEsclavo detenido")
