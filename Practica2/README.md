# 🔁 Práctica 2 — Comunicación mediante archivos

## 📌 Descripción

La práctica demuestra una comunicación cliente-servidor básica mediante dos
archivos compartidos. El servidor vigila `entrada_servidor.txt`, convierte un
entero decimal no negativo a binario y escribe el resultado en
`salida_servidor.txt`.

> **Estado del repositorio:** actualmente solo está incluido el proceso
> servidor. No se debe ejecutar `cliente/cliente.py`, porque ese archivo no
> forma parte de esta carpeta. La solicitud se realiza escribiendo directamente
> en el archivo de entrada.

## 📦 Requisitos

- Python 3.10 o superior.
- Dos terminales.
- No requiere dependencias externas.

```bash
python3 --version
```

## ▶️ Ejecución paso a paso

Desde la raíz del repositorio:

### 1. Iniciar el servidor

```bash
cd Practica2
python3 servidor.py
```

El servidor crea automáticamente la carpeta `comunicacion/` y sus archivos.
Mantén esta terminal abierta.

### 2. Enviar una solicitud

En otra terminal, desde `Practica2/`:

```bash
printf '10' > comunicacion/entrada_servidor.txt
cat comunicacion/salida_servidor.txt
```

Resultado esperado:

```text
1010
```

El servidor procesa cada cambio del archivo aproximadamente una vez por
segundo. Para probar otro valor, sobrescribe el archivo:

```bash
printf '9688' > comunicacion/entrada_servidor.txt
cat comunicacion/salida_servidor.txt
```

### 3. Detener el servidor

En la terminal del servidor, presiona `Ctrl+C`.

## 🧪 Prueba sin iniciar el servidor

```bash
python3 -c "from servidor import procesar_mensaje; print(procesar_mensaje('10'))"
```

Resultado esperado: `1010`.

También se validan entradas incorrectas:

```bash
python3 -c "from servidor import procesar_mensaje; print(procesar_mensaje('-1'))"
```

## 📂 Estructura

```text
Practica2/
├── README.md
├── servidor.py
└── comunicacion/                 # se crea al ejecutar el servidor
    ├── entrada_servidor.txt
    └── salida_servidor.txt
```

Flujo: **solicitud → archivo de entrada → servidor → archivo de salida**.
