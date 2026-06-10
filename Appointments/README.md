# Appointments

Generic appointment scheduling platform for any application. Consumer products register with an **application code** and manage isolated providers and schedules.

| Layer | Technology |
|-------|------------|
| Frontend | React + TypeScript + Vite |
| Backend | FastAPI + SQLAlchemy |
| Database | PostgreSQL (`appointments`) |

Medic and other products integrate as consumers — not as hosts of this service. The `medic` application code is seeded as an example consumer for healthcare integrations.

## Project structure

```
Appointments/
├── api/                 # FastAPI backend
├── web/                 # React admin UI
├── docker-compose.yml   # PostgreSQL on port 5433
├── infra/postgres/
└── README.md
```

See also:

- [api/README.md](api/README.md) — backend setup and API reference
- [web/README.md](web/README.md) — React UI setup

## Prerequisites

- Python 3.11+
- Node.js 20+
- Docker

## Quick start

### 1. Database

```bash
docker compose up -d
```

Database: `appointments` on `localhost:5433` (user/password: `appointments` / `appointments`)

### 2. API

```bash
cd api
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8000
```

- API: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`
- Health: `GET /health`

### 3. Web UI

```bash
cd web
npm install
npm run dev
```

- UI: `http://localhost:5173`

## Multi-application model

Each consuming application registers once:

```http
POST /api/v1/applications
Content-Type: application/json

{
  "code": "medic",
  "name": "Medic Platform",
  "description": "Healthcare information system"
}
```

All resources are scoped by `app_code`:

```http
GET  /api/v1/applications/{app_code}/providers
POST /api/v1/applications/{app_code}/providers
GET  /api/v1/applications/{app_code}/appointments
POST /api/v1/applications/{app_code}/appointments
PATCH /api/v1/applications/{app_code}/appointments/{id}
DELETE /api/v1/applications/{app_code}/appointments/{id}
```

### Attendee fields (generic)

| Field | Description |
|-------|-------------|
| `attendee_external_id` | ID from the consuming app (MRN, user ID, customer ID, …) |
| `attendee_display_name` | Human-readable name shown in the UI |

### Default applications

Seeded on API startup: `medic`, `demo`

## Integrating a new application

1. `POST /api/v1/applications` with a unique `code` (lowercase, hyphens allowed)
2. Create providers under `/api/v1/applications/{code}/providers`
3. Book appointments with attendee IDs from your system
4. Set `VITE_DEFAULT_APP_CODE={code}` in the React app, or call the API from your own UI

### Example: healthcare consumer

Register your application, then book appointments with:

- Application code: e.g. `medic`
- `attendee_external_id`: patient or user ID from your system

## Configuration

| Variable | Location | Purpose |
|----------|----------|---------|
| `DATABASE_URL` | `api/.env` | PostgreSQL connection |
| `CORS_ORIGINS` | `api/.env` | Allowed frontend origins |
| `VITE_API_BASE_URL` | `web/.env` | API base path (default `/api/v1`) |
| `VITE_DEFAULT_APP_CODE` | `web/.env` | Default application in UI |
