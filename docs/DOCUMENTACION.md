# Agri Intelligence System — Documentación Técnica

## 1. Descripción General

Plataforma mobile-first que recomienda los 3 cultivos más convenientes para un agricultor según ubicación, tipo de suelo, acceso a agua y temporada.

**Stack tecnológico:**

| Componente | Tecnología |
|------------|------------|
| Backend | FastAPI (Python) |
| Frontend | Next.js 16 (React, TypeScript, Tailwind CSS) |
| Base de datos | PostgreSQL 16 |
| Contenedores | Docker + Docker Compose |
| Orquestación | Kubernetes (pendiente) |
| Cloud | AWS (pendiente) |

---

## 2. Estructura del Proyecto

```
agri-intelligence-system/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                      # FastAPI app principal
│   │   ├── db/
│   │   │   ├── __init__.py
│   │   │   └── database.py              # Conexión PostgreSQL, sesión, Base
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── db_models.py             # Modelos SQLAlchemy (Crop, Zone, Price)
│   │   │   └── recommendation.py        # Pydantic schemas (request/response)
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   └── recommendations.py       # POST /recommendations
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── recommendation_engine.py # Lógica de filtro, scoring y ranking
│   │   └── utils/
│   │       ├── __init__.py
│   │       └── seed.py                  # Datos iniciales (8 cultivos, 5 zonas)
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .dockerignore
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── layout.tsx               # Layout con header, PWA, viewport
│   │   │   ├── page.tsx                 # Página principal
│   │   │   └── globals.css              # Tailwind imports
│   │   ├── components/
│   │   │   ├── RecommendationForm.tsx   # Formulario mobile-first
│   │   │   └── RecommendationResult.tsx # Tarjeta de resultado con barras
│   │   ├── lib/
│   │   │   └── api.ts                   # Cliente HTTP para la API
│   │   └── types/
│   │       └── index.ts                 # Interfaces TypeScript
│   ├── public/
│   │   ├── manifest.json                # PWA manifest
│   │   ├── sw.js                        # Service Worker básico
│   │   └── icons/
│   │       ├── icon-192.svg
│   │       └── icon-512.svg
│   ├── next.config.ts                   # Proxy /api/* → backend
│   └── package.json
├── docker-compose.yml                   # PostgreSQL + Backend
├── k8s/                                 # Pendiente
├── infra/                               # Pendiente
├── docs/                                # Documentación
└── README.md
```

---

## 3. Flujo de Usuario

1. El usuario abre la app en el navegador (o desde el móvil como PWA)
2. Completa el formulario:
   - Latitud / Longitud
   - Tipo de suelo (arenoso, arcilloso, limoso, franco)
   - Temporada (verano, invierno, otoño, primavera)
   - Acceso a agua (checkbox)
3. Hace clic en "Obtener recomendaciones"
4. El frontend envía POST `/api/recommendations` (proxy → backend)
5. El motor de recomendación procesa los datos
6. Se muestran los 3 cultivos con score de ganancia, riesgo y explicación

---

## 4. API REST

### Health Check

```
GET /health
```

**Response:**
```json
{ "status": "ok" }
```

### Recomendaciones

```
POST /recommendations
```

**Request:**
```json
{
  "lat": -12.0,
  "lon": -77.0,
  "soil_type": "franco",
  "water_access": true,
  "season": "verano"
}
```

**Response:**
```json
{
  "recommendations": [
    {
      "crop": "trigo",
      "profit_score": 0.73,
      "risk_score": 0.32,
      "reason": "Clima favorable. Buen precio de mercado"
    }
  ]
}
```

---

## 5. Motor de Recomendación

### Paso 1: Filtro

Se eliminan cultivos que:
- No coinciden con el tipo de suelo
- No tienen acceso a agua (si el cultivo requiere agua y no hay acceso)
- No toleran la temperatura promedio de la zona

### Paso 2: Scoring

```
score = 0.4 × clima_match + 0.3 × precio + 0.2 × riesgo + 0.1 × agua
```

| Factor | Peso | Cálculo |
|--------|------|---------|
| clima_match | 0.4 | Proximidad de la temperatura al rango óptimo |
| precio | 0.3 | Precio normalizado (0-1) según temporada |
| riesgo | 0.2 | Inverso de condiciones favorables |
| agua | 0.1 | Disponibilidad vs. requerimiento del cultivo |

### Paso 3: Ranking

Orden descendente por profit_score, retorna top 3.

---

## 6. Modelo de Datos

### crops

| Columna | Tipo | Descripción |
|---------|------|-------------|
| id | Integer (PK) | Identificador único |
| name | String | Nombre del cultivo (único) |
| optimal_temp_min | Float | Temperatura mínima óptima (°C) |
| optimal_temp_max | Float | Temperatura máxima óptima (°C) |
| water_required | String | Requerimiento de agua: bajo, medio, alto |
| soil_types | JSON | Lista de tipos de suelo compatibles |

### zones

| Columna | Tipo | Descripción |
|---------|------|-------------|
| id | Integer (PK) | Identificador único |
| lat | Float | Latitud |
| lon | Float | Longitud |
| avg_temp | Float | Temperatura promedio (°C) |
| rainfall | Float | Precipitación anual (mm) |

### prices

| Columna | Tipo | Descripción |
|---------|------|-------------|
| id | Integer (PK) | Identificador único |
| crop_id | Integer (FK) | Referencia a crops.id |
| avg_price | Float | Precio promedio por unidad |
| season | String | Temporada (verano, invierno, otoño, primavera) |

---

## 7. Datos Iniciales (Seed)

**8 cultivos:**

| Cultivo | Temp °C | Agua | Suelos |
|---------|---------|------|--------|
| Maíz | 20-30 | medio | franco, arenoso |
| Arroz | 25-35 | alto | arcilloso |
| Fríjol | 18-28 | bajo | franco, limoso |
| Trigo | 15-25 | medio | franco, arcilloso |
| Papa | 12-22 | medio | arenoso, franco |
| Tomate | 18-28 | alto | franco, arenoso |
| Cebada | 12-24 | bajo | arenoso, limoso |
| Yuca | 22-32 | bajo | arenoso |

**5 zonas:**

| Ubicación | Lat | Lon | Temp | Lluvia |
|-----------|-----|-----|------|--------|
| Lima, Perú | -12.0 | -77.0 | 22°C | 50mm |
| La Paz, Bolivia | -16.5 | -68.2 | 16°C | 400mm |
| Buenos Aires, Argentina | -33.5 | -58.0 | 18°C | 1000mm |
| Quito, Ecuador | -2.0 | -78.0 | 26°C | 500mm |
| Recife, Brasil | -8.0 | -35.0 | 25°C | 200mm |

**Precios:** cada cultivo tiene precio para verano e invierno.

---

## 8. Cómo Ejecutar

### Requisitos
- Docker + Docker Compose
- Node.js 20+

### Backend + Base de Datos

```bash
# Iniciar servicios (PostgreSQL + FastAPI)
docker compose up -d

# Verificar estado
curl http://localhost:8000/health

# Ver logs del seed
docker compose logs backend
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Abrir en el navegador: **http://localhost:3000**

### Probar la API

```bash
curl -X POST http://localhost:8000/recommendations \
  -H "Content-Type: application/json" \
  -d '{"lat": -12.0, "lon": -77.0, "soil_type": "franco", "water_access": true, "season": "verano"}'
```

Documentación interactiva: **http://localhost:8000/docs**

---

## 9. Estrategia de Branches (GitHub Flow)

- `main` — Rama principal, siempre lista para producción
- `feature/*` — Ramas para nuevas funcionalidades (ej. `feature/backend-fastapi`)
- `fix/*` — Ramas para correcciones
- `chore/*` — Ramas para configuración y tooling

Las ramas `agave-quartz` y `mule-deer-tumbleweed` fueron creadas automáticamente por Warp terminal. No son parte del flujo de trabajo.

---

## 10. Roadmap (Post-MVP)

1. Integración con datos climáticos reales (API externa)
2. Modelos de predicción ML
3. Sistema de saturación de mercado
4. Mapa interactivo
5. Autenticación de usuarios
6. Tests automatizados
7. Pipeline CI/CD (GitHub Actions)
8. Despliegue a Kubernetes en AWS

---

## 11. Historial de Implementación (Sprint 1)

| # | Tarea | Estado |
|---|-------|--------|
| 1 | Scaffold del proyecto (FastAPI + directorios) | Completado |
| 2 | Pydantic schemas para request/response | Completado |
| 3 | Conexión a PostgreSQL (engine, session, Base) | Completado |
| 4 | Modelos SQLAlchemy (Crop, Zone, Price) | Completado |
| 5 | Motor de recomendación (filtro + scoring + ranking) | Completado |
| 6 | Endpoint POST /recommendations | Completado |
| 7 | Seed data (8 cultivos, 5 zonas, precios) | Completado |
| 8 | Docker Compose (PostgreSQL + Backend) | Completado |
| 9 | Next.js PWA mobile-first (formulario + resultados) | Completado |
| 10 | Proxy API (/api/* → backend) | Completado |
| 11 | Service Worker + PWA manifest | Completado |
| 12 | Suelo como array JSON (soporte multi-suelo) | Completado |
