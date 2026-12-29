# 🧵 Práctica 3 — Sincronización de procesos

## 📌 Descripción

Aplicación web para observar cinco ejercicios de sincronización implementados
con **Java/Spring Boot** y una interfaz **React/Vite**:

1. Estacionamiento.
2. Cajero automático compartido.
3. Productor-consumidor.
4. Puente.
5. Centro de impresión.

Los cinco endpoints están implementados en el backend.

## 📦 Requisitos

- JDK 21.
- Maven 3.9 o superior.
- Node.js 20 LTS o superior y npm.

```bash
java -version
mvn -version
node --version
npm --version
```

## ⚙️ Instalación

Desde `Practica3/`:

```bash
cd frontend
npm ci
cd ..
```

## ▶️ Ejecución

Se necesitan dos terminales.

### Terminal 1 — backend

Desde `Practica3/`:

```bash
cd backend
mvn spring-boot:run
```

Queda disponible en <http://localhost:8080>.

### Terminal 2 — frontend

Desde otra terminal, en `Practica3/`:

```bash
cd frontend
npm run dev
```

Abre la URL que muestre Vite, normalmente
<http://localhost:5173>. El proxy `/api` dirige las solicitudes al backend.

## 🔎 Verificación por API

Con el backend iniciado:

```bash
curl "http://localhost:8080/api/ejercicios/1/estacionamiento?vehiculos=10&permisosSemaforo=4&estadiaMs=20"
curl "http://localhost:8080/api/ejercicios/2/cajero?saldoInicial=1000&retiroProceso1=300&retiroProceso2=250&depositoProceso3=200&usarMutex=true&repeticiones=50"
curl "http://localhost:8080/api/ejercicios/3/productor-consumidor?espacios=5&elementos=0"
curl "http://localhost:8080/api/ejercicios/4/puente"
curl "http://localhost:8080/api/ejercicios/5/impresion?documentos=3&omitir=NINGUNO&timeoutMs=250&trabajoMs=20"
```

Para observar una condición de carrera en el cajero, cambia
`usarMutex=true` por `usarMutex=false`. En impresión, `omitir` acepta
`NINGUNO`, `REVISION`, `IMPRESION` o `DISENO`.

## ✅ Pruebas de compilación

```bash
cd backend
mvn test
cd ../frontend
npm run build
```

## 📂 Estructura

```text
Practica3/
├── backend/                 # API Spring Boot
│   └── pom.xml
├── frontend/                # React/Vite
│   ├── package.json
│   └── package-lock.json
├── APE3_Grupo4-1.pdf
└── README.md
```

## 🛑 Detener

Presiona `Ctrl+C` en cada terminal.
