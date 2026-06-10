# Appointments API

FastAPI backend for the generic Appointments scheduling platform.

## Stack

- Python 3.11+
- FastAPI
- SQLAlchemy 2
- PostgreSQL
- Pydantic v2

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS/Linux
pip install -r requirements.txt
copy .env.example .env          # Windows
cp .env.example .env            # macOS/Linux
```

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

- Swagger UI: `http://localhost:8000/docs`
- Health: `GET /health`

## Project layout

```
api/
├── app/
│   ├── core/                  # config, database, security
│   ├── modules/
│   │   ├── applications/      # Consumer app registry
│   │   ├── appointments/      # Scheduling
│   │   └── providers/         # Provider directory
│   └── main.py
├── requirements.txt
└── .env.example
```

## API reference

### Applications

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/api/v1/applications` | List active applications |
| POST | `/api/v1/applications` | Register a new application |

### Providers (scoped by application)

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/api/v1/applications/{app_code}/providers` | List providers |
| POST | `/api/v1/applications/{app_code}/providers` | Create provider |
| GET | `/api/v1/applications/{app_code}/providers/{id}` | Get provider |

### Appointments (scoped by application)

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/api/v1/applications/{app_code}/appointments` | List appointments |
| POST | `/api/v1/applications/{app_code}/appointments` | Create appointment |
| GET | `/api/v1/applications/{app_code}/appointments/{id}` | Get appointment |
| PATCH | `/api/v1/applications/{app_code}/appointments/{id}` | Update appointment |
| DELETE | `/api/v1/applications/{app_code}/appointments/{id}` | Delete appointment |

### Appointment statuses

`scheduled` · `checked_in` · `completed` · `cancelled` · `no_show`

## Environment variables

```env
DATABASE_URL=postgresql://appointments:appointments@localhost:5433/appointments
SECRET_KEY=change-me-in-production
CORS_ORIGINS=["http://localhost:5173","http://localhost:5280"]
```

## Database

Start PostgreSQL from the Appointments repo root:

```bash
docker compose up -d
```

Tables are created on API startup. Default applications `medic` and `demo` are seeded automatically.
