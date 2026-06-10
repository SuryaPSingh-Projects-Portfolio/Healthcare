# Healthcare — Appointments

> Generic appointment scheduling platform: multi-tenant by application code, with a FastAPI backend and React admin UI.

## Project

| | |
|---|---|
| **App** | [Appointments/](Appointments/) — FastAPI, SQLAlchemy, PostgreSQL; React + Vite |
| **Docs** | [Appointments/README.md](Appointments/README.md) — setup, API, integration guide |

## Quick start

```bash
cd Appointments
docker compose up -d
cd api && python -m venv .venv && pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
# separate terminal:
cd web && npm install && npm run dev
```

See [Appointments/README.md](Appointments/README.md) for full configuration and API details.

## License

MIT — see [LICENSE](LICENSE).
