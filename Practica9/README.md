# 🔐 Práctica 9 — Exclusión mutua distribuida

## 📌 Descripción

Simulación con tres nodos y procesos de Python de tres algoritmos de exclusión
mutua distribuida:

1. Servidor centralizado.
2. Ricart–Agrawala con relojes lógicos de Lamport.
3. Anillo de token.

Cada nodo solicita, utiliza y libera una sección crítica simulada.

## 📦 Requisitos

- Python 3.8 o superior.
- No requiere librerías externas.

```bash
python3 --version
```

## ▶️ Ejecución

Desde `Practica9/`:

```bash
python3 algoritmos_exclusion.py
```

Selecciona:

```text
1. Servidor Centralizado
2. Ricart y Agrawala
3. Anillo de Token
```

También puedes ejecutar una opción automáticamente:

```bash
printf '1\n' | python3 algoritmos_exclusion.py
printf '2\n' | python3 algoritmos_exclusion.py
printf '3\n' | python3 algoritmos_exclusion.py
```

Cada algoritmo crea tres procesos y cada nodo entra dos veces a la sección
crítica. La ejecución termina automáticamente.

## 🔄 Algoritmos

| Algoritmo | Coordinación | Riesgo principal |
|---|---|---|
| Centralizado | Un servidor otorga `GRANT` | El servidor es punto único de falla |
| Ricart–Agrawala | Solicitudes y respuestas entre nodos | Un nodo que no responde puede bloquear |
| Anillo de token | Un token circula entre nodos | La pérdida del token detiene el acceso |

## ⚠️ Experimento de inanición

El valor actual en `algoritmos_exclusion.py` es:

```python
ALWAYS_REQUEST_NODE = 0
```

Con `3`, el Nodo 0 vuelve a solicitar el token cada vez que lo recibe. Para
comparar con el comportamiento normal, edita temporalmente el valor a:

```python
ALWAYS_REQUEST_NODE = None
```

Luego ejecuta la opción `3` en cada caso:

```bash
python3 algoritmos_exclusion.py
```

## ✅ Verificación

La consola debe mostrar mensajes `ENTRA` y `SALE` sin que dos nodos estén dentro
de la sección crítica al mismo tiempo. Deben observarse:

- permisos `GRANT` en el modo centralizado;
- relojes lógicos y respuestas en Ricart–Agrawala;
- recorrido `Nodo 0 → Nodo 1 → Nodo 2 → Nodo 0` en el anillo.

## 📂 Estructura

```text
Practica9/
├── algoritmos_exclusion.py
├── Ape9_Juan_Veintimilla.pdf
└── README.md
```

## 🛑 Detener

Si necesitas finalizar una simulación manualmente:

```text
Ctrl+C
```
