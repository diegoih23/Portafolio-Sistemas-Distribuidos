# 🗳️ Práctica 10 — Algoritmo Bully

## 📌 Descripción

Simulación en Java del algoritmo Bully para elegir un coordinador. Se crean
cinco procesos (`P1`–`P5`), se desactiva el coordinador inicial `P5` y el
proceso activo con mayor identificador, `P4`, anuncia el nuevo coordinador.

## 📦 Requisitos

- JDK 21 o superior.
- `javac` y `java` disponibles en el `PATH`.
- No requiere dependencias externas.

```bash
java -version
javac -version
```

## ▶️ Ejecución

Desde la raíz del repositorio:

```bash
cd Practica10/Practica_Bully
javac Proceso.java
java Proceso
```

En una sola orden:

```bash
javac Proceso.java && java Proceso
```

## 🔎 Verificación

La salida debe mostrar:

1. `P5` activo y coordinador al inicio.
2. `P5` inactivo durante la falla.
3. Mensajes `ELECTION` y respuestas `OK`.
4. Anuncio `COORDINATOR` de `P4`.
5. `P4` como coordinador final y `P5` inactivo.

La implementación reinicia el contador antes de la elección y normalmente
reporta `Total de mensajes: 9`. El tiempo de convergencia varía según el equipo.

## 📂 Estructura

```text
Practica10/
├── Practica_Bully/
│   ├── Proceso.java
│   └── Proceso.class       # puede regenerarse al compilar
├── Ape10_Juan_Veintimilla.pdf
└── README.md
```

## 🧹 Limpiar y repetir

Desde `Practica10/Practica_Bully/`:

```bash
rm -f Proceso.class
javac Proceso.java
java Proceso
```

En Windows PowerShell:

```powershell
Remove-Item Proceso.class -ErrorAction SilentlyContinue
javac Proceso.java
java Proceso
```
