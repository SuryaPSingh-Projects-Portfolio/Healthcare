# Appointments Web

React frontend for the generic Appointments scheduling platform.

## Stack

- React 19
- TypeScript
- Vite

## Setup

```bash
npm install
copy .env.example .env          # Windows
cp .env.example .env            # macOS/Linux
```

## Run

```bash
npm run dev
```

UI: `http://localhost:5173`

Ensure the API is running on port 8000. Vite proxies `/api` to `http://localhost:8000`.

## Build

```bash
npm run build
npm run preview
```

## Project layout

```
web/
├── src/
│   ├── api/client.ts      # API client
│   ├── types.ts           # TypeScript types
│   ├── App.tsx            # Main scheduling UI
│   └── App.css
├── vite.config.ts         # Dev server + API proxy
└── .env.example
```

## Features

- Application selector (switch between consumer apps)
- Book appointments with generic attendee fields
- List and update appointment status
- Create sample providers per application

## Environment variables

```env
VITE_API_BASE_URL=/api/v1
VITE_DEFAULT_APP_CODE=medic
```

| Variable | Default | Description |
|----------|---------|-------------|
| `VITE_API_BASE_URL` | `/api/v1` | API base URL (proxied in dev) |
| `VITE_DEFAULT_APP_CODE` | `medic` | Application selected on load |

## API dependency

Requires [Appointments API](../api/README.md) at `http://localhost:8000`.
