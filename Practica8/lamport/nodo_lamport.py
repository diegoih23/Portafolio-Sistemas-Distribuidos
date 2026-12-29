"""Relojes logicos de Lamport. Uso: python3 nodo_lamport.py 1|2|3"""
import socket
import sys
import threading

NODOS = {1: "192.168.56.1", 2: "192.168.56.11", 3: "192.168.56.12"}
PUERTO = 5002
yo = int(sys.argv[1])
contador = 0
candado = threading.Lock()

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("0.0.0.0", PUERTO))


def log(linea):
    print(linea)
    with open(f"lamport_pc{yo}.log", "a") as f:
        f.write(linea + "\n")


def recibir():
    global contador
    while True:
        datos, _ = s.recvfrom(1024)
        origen, recibido, texto = datos.decode().split("|", 2)
        with candado:
            antes = contador
            contador = max(contador, int(recibido)) + 1
            log(f"RECIBE de PC{origen} L={recibido} '{texto}' | max({antes},{recibido})+1 = {contador}")


threading.Thread(target=recibir, daemon=True).start()
print(f"PC{yo} lista. Escribe: destino mensaje (ej. '2 hola') o 'salir'")

while True:
    linea = input()
    if linea == "salir":
        break
    destino, _, texto = linea.partition(" ")
    if not destino.isdigit() or int(destino) not in NODOS or int(destino) == yo:
        print("Destino no valido")
        continue
    with candado:
        contador += 1
        s.sendto(f"{yo}|{contador}|{texto}".encode(), (NODOS[int(destino)], PUERTO))
        log(f"ENVIA a PC{destino} L={contador} '{texto}'")
