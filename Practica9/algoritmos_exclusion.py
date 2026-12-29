from multiprocessing import Event, Process, Queue
from queue import Empty
from random import choice, uniform
from time import sleep
from typing import List, Optional, Tuple


NUM_NODES = 3
ENTRIES_PER_NODE = 2
ALWAYS_REQUEST_NODE: Optional[int] = 0


def execute_critical_section(node_id: int, algorithm: str) -> None:
    """Simula el trabajo que se realiza dentro de la sección crítica."""
    print(f"[{algorithm}] Nodo {node_id} ENTRA a la sección crítica", flush=True)
    sleep(uniform(0.5, 1.5))
    print(f"[{algorithm}] Nodo {node_id} SALE de la sección crítica", flush=True)


# ---------------------------------------------------------------------------
# 1. Servidor centralizado
# ---------------------------------------------------------------------------
def centralized_server(
    request_queue: Queue,
    grant_queues: List[Queue],
    release_queue: Queue,
    stop_event: Event,
) -> None:
    """Otorga la sección crítica a un nodo cada vez."""
    granted_to: Optional[int] = None

    while not stop_event.is_set():
        # Primero se procesan liberaciones para no mantener bloqueado el recurso.
        try:
            released_node = release_queue.get_nowait()
            granted_to = None
            print(
                f"[Centralizado] Servidor: Nodo {released_node} liberó la SC",
                flush=True,
            )
        except Empty:
            pass

        if granted_to is None:
            try:
                requested_node = request_queue.get(timeout=0.1)
            except Empty:
                continue

            granted_to = requested_node
            grant_queues[requested_node].put("GRANT")
            print(
                f"[Centralizado] Servidor: permiso otorgado al Nodo "
                f"{requested_node}",
                flush=True,
            )


def centralized_node(
    node_id: int,
    request_queue: Queue,
    grant_queue: Queue,
    release_queue: Queue,
) -> None:
    for _ in range(ENTRIES_PER_NODE):
        sleep(uniform(1, 4))
        print(f"[Centralizado] Nodo {node_id} solicita la SC", flush=True)
        request_queue.put(node_id)

        if grant_queue.get() == "GRANT":
            execute_critical_section(node_id, "Centralizado")
            release_queue.put(node_id)


def run_centralized() -> None:
    request_queue = Queue()
    release_queue = Queue()
    grant_queues = [Queue() for _ in range(NUM_NODES)]
    stop_event = Event()

    server = Process(
        target=centralized_server,
        args=(request_queue, grant_queues, release_queue, stop_event),
    )
    nodes = [
        Process(
            target=centralized_node,
            args=(node_id, request_queue, grant_queues[node_id], release_queue),
        )
        for node_id in range(NUM_NODES)
    ]

    server.start()
    for node in nodes:
        node.start()
    for node in nodes:
        node.join()

    stop_event.set()
    server.join(timeout=2)
    if server.is_alive():
        server.terminate()
        server.join()


# ---------------------------------------------------------------------------
# 2. Ricart y Agrawala
# ---------------------------------------------------------------------------
Message = Tuple[str, int, int]


def ricart_agrawala_node(
    node_id: int, queues: List[Queue], num_nodes: int
) -> None:
    logical_clock = 0

    for _ in range(ENTRIES_PER_NODE):
        sleep(uniform(1, 4))
        logical_clock += 1
        request_time = logical_clock
        replies_received = 0
        deferred_nodes: List[int] = []

        print(
            f"[R&A] Nodo {node_id} solicita la SC "
            f"(reloj lógico: {request_time})",
            flush=True,
        )

        for destination in range(num_nodes):
            if destination != node_id:
                queues[destination].put(("REQUEST", node_id, request_time))

        while replies_received < num_nodes - 1:
            message_type, source_id, message_time = queues[node_id].get()

            if message_type == "REPLY":
                replies_received += 1
                continue

            # Es una solicitud de otro nodo: actualizar el reloj de Lamport.
            logical_clock = max(logical_clock, message_time) + 1
            own_request_has_priority = (
                request_time < message_time
                or (
                    request_time == message_time
                    and node_id < source_id
                )
            )

            if own_request_has_priority:
                deferred_nodes.append(source_id)
            else:
                queues[source_id].put(("REPLY", node_id, logical_clock))

        execute_critical_section(node_id, "R&A")

        # Al salir, se responden las solicitudes que fueron aplazadas.
        logical_clock += 1
        for destination in deferred_nodes:
            queues[destination].put(("REPLY", node_id, logical_clock))


def run_ricart_agrawala() -> None:
    queues = [Queue() for _ in range(NUM_NODES)]
    nodes = [
        Process(
            target=ricart_agrawala_node,
            args=(node_id, queues, NUM_NODES),
        )
        for node_id in range(NUM_NODES)
    ]

    for node in nodes:
        node.start()
    for node in nodes:
        node.join()


# ---------------------------------------------------------------------------
# 3. Anillo de Token
# ---------------------------------------------------------------------------
def token_ring_node(
    node_id: int,
    queues: List[Queue],
    num_nodes: int,
    initial_token: bool = False,
) -> None:
    has_token = initial_token

    for _ in range(ENTRIES_PER_NODE):
        if not has_token:
            queues[node_id].get()  # El nodo permanece bloqueado hasta recibirlo.
            has_token = True

        wants_critical_section = (
            node_id == ALWAYS_REQUEST_NODE
            if ALWAYS_REQUEST_NODE is not None
            else choice((True, True, False))
        )

        if wants_critical_section:
            execute_critical_section(node_id, "Anillo")
        else:
            print(
                f"[Anillo] Nodo {node_id} recibió el token, "
                "pero no solicita la SC",
                flush=True,
            )

        has_token = False
        next_node = (node_id + 1) % num_nodes
        queues[next_node].put("TOKEN")
        print(
            f"[Anillo] Nodo {node_id} pasa el token al Nodo {next_node}",
            flush=True,
        )
        sleep(uniform(0.5, 1.5))


def run_token_ring() -> None:
    queues = [Queue() for _ in range(NUM_NODES)]
    nodes = [
        Process(
            target=token_ring_node,
            args=(node_id, queues, NUM_NODES, node_id == 0),
        )
        for node_id in range(NUM_NODES)
    ]

    for node in nodes:
        node.start()
    for node in nodes:
        node.join()


def main() -> None:
    options = {
        "1": ("Servidor Centralizado", run_centralized),
        "2": ("Ricart y Agrawala", run_ricart_agrawala),
        "3": ("Anillo de Token", run_token_ring),
    }

    print("\n--- Práctica 9: Exclusión Mutua Distribuida ---")
    for number, (name, _) in options.items():
        print(f"{number}. {name}")

    selected = input("Seleccione el algoritmo (1-3): ").strip()
    option = options.get(selected)

    if option is None:
        print("Opción no válida.")
        return

    print(f"\nEjecutando: {option[0]}\n")
    option[1]()


if __name__ == "__main__":
    main()
