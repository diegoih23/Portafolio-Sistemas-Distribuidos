"""Berkeley: coordinador (PC1). El reloj de la PC1 es SIMULADO."""
import socket
import time
from datetime import datetime

ESCLAVOS = ["192.168.56.11", "192.168.56.12"]
PUERTO = 5001
ajuste_pc1 = 120.0  # desfase simulado en segundos


def reloj():
    return time.time() + ajuste_pc1


def hora(t):
    return datetime.fromtimestamp(t).strftime("%H:%M:%S.%f")


def consultar(s, ip):
    t1 = reloj()
    s.sendto(b"HORA?", (ip, PUERTO))
    datos, _ = s.recvfrom(1024)
    t3 = reloj()
    remoto = float(datos.decode().split("=")[1])
    rtt = t3 - t1
    dif = remoto + rtt / 2 - t3  # compensa la latencia
    print(f"{ip}: hora {hora(remoto)} | RTT {rtt * 1000:.3f} ms | diferencia {dif:+.6f} s")
    return dif


with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(3)
    try:
        print(f"PC1 (coordinador): {hora(reloj())}\n--- Pedir las horas ---")
        difs = {ip: consultar(s, ip) for ip in ESCLAVOS}
        promedio = sum(difs.values()) / (len(difs) + 1)
        print(f"\nPromedio: {promedio:+.6f} s respecto a PC1\n--- Ajustes ---")
        for ip, dif in difs.items():
            ajuste = promedio - dif
            s.sendto(f"AJUSTA={ajuste:.6f}".encode(), (ip, PUERTO))
            s.recvfrom(1024)
            print(f"{ip}: ajusta {ajuste:+.6f} s -> OK")
        ajuste_pc1 += promedio
        print(f"PC1: ajusta {promedio:+.6f} s (simulado)\n--- Verificación ---")
        for ip in ESCLAVOS:
            consultar(s, ip)
        print(f"PC1 quedó en: {hora(reloj())}")
    except socket.timeout:
        print("Un esclavo no respondió. ¿Está ejecutándose en las dos VM?")
