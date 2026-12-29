"""Vectores de tiempo. Uso: python3 nodo_vectores.py 1|2|3"""
import json
import socket
import sys
import threading

NODOS = {1: "192.168.56.1", 2: "192.168.56.11", 3: "192.168.56.12"}
PUERTO = 5003
yo = int(sys.argv[1])
vector = [0, 0, 0]
recibidos = []
candado = threading.Lock()

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("0.0.0.0", PUERTO))


def log(linea):
    print(linea)
    with open(f"vectores_pc{yo}.log", "a") as f:
        f.write(linea + "\n")


def antes(a, b):
    return a != b and all(x <= y for x, y in zip(a, b))


def recibir():
    while True:
        datos, _ = s.recvfrom(1024)
        m = json.loads(datos)
        v = m["vector"]
        with candado:
            previo = vector.copy()
            for i in range(3):
                vector[i] = max(vector[i], v[i])
            vector[yo - 1] += 1
            log(f"RECIBE de PC{m['origen']} V={v} '{m['texto']}' | {previo} -> {vector}")
            for texto, w in recibidos:
                if antes(w, v):
                    relacion = "ocurrio antes que"
                elif antes(v, w):
                    relacion = "ocurrio despues que"
                else:
                    relacion = "es CONCURRENTE con"
                log(f"  '{m['texto']}' {v} {relacion} '{texto}' {w}")
            recibidos.append((m["texto"], v))


threading.Thread(target=recibir, daemon=True).start()
print(f"PC{yo} lista. Escribe: destino mensaje, 'local' o 'salir'")

while True:
    linea = input()
    if linea == "salir":
        break
    if linea == "local":
        with candado:
            vector[yo - 1] += 1
            log(f"EVENTO LOCAL {vector}")
        continue
    destino, _, texto = linea.partition(" ")
    if destino not in ("1", "2", "3") or int(destino) == yo or not texto:
        print("Escribe: destino mensaje (ej. '3 hola')")
        continue
    with candado:
        vector[yo - 1] += 1
        datos = json.dumps({"origen": yo, "vector": vector, "texto": texto})
        s.sendto(datos.encode(), (NODOS[int(destino)], PUERTO))
        log(f"ENVIA a PC{destino} V={vector} '{texto}'")
