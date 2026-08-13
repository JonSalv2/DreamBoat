# DreamBoat

A dream journal web app in progress. Currently a cleanly layered persistence slice for saving and listing dream entries, demoable through Swagger UI. Frontend, users, authentication, and LLM-assisted reflection are still ahead.

This is a personal portfolio project, built phase-by-phase from a written build plan.

## Status

**What works today**

- FastAPI app running under Uvicorn
- `POST /entries` accepts a dream (title, text) and persists it to PostgreSQL
- `GET /entries` returns every saved entry
- Layered architecture: `web` -> `service` -> `data`
- Postgres round-trip verified through Swagger UI

**Not built yet**

- Frontend (Jinja2 + HTMX templates planned)
- Users, authentication, and per-user data
- Alembic migrations (currently using `SQLModel.metadata.create_all` for dev)
- Automated test suite (pytest + TestClient, next up)
- LLM-assisted dream interpretation and motif tracking

## Stack

- **FastAPI + Uvicorn**: backend and dev server
- **SQLModel**: one abstraction covering both ORM rows and validation
- **PostgreSQL**: persistence
- **Pydantic**: request/response validation, bundled with FastAPI
- **python-dotenv**: local env var loading

Frontend will be Jinja2 templates + HTMX rather than a separate React SPA. Deliberate call to keep the backend in control and skip a second build pipeline for a project this size.

## Architecture

```
app/
├── main.py              # FastAPI app entrypoint
├── web/                 # HTTP routing (thin, no business logic)
│   └── dream_routes.py
├── service/             # Business logic
│   └── dream_service.py
└── data/                # Database access
    ├── database.py      # engine + session
    ├── models.py        # SQLModel table definitions
    └── schema.py        # request/response schemas
```

Requests flow `web` -> `service` -> `data`, never around it. Route functions never touch the database directly; they hand off to the service layer.

## Running it locally

### Prerequisites

- Python 3.14 (developed on this; 3.11+ should work)
- PostgreSQL running locally

### 1. Clone

```bash
git clone https://github.com/JonSalv2/DreamBoat.git
cd DreamBoat
```

### 2. Create the database and a dedicated user

```bash
createuser -P dreamuser        # you will be prompted for a password
createdb -O dreamuser dreamboat
```

### 3. Set up your environment file

```bash
cp .env.example .env
```

Then open `.env` and set the password you just chose for `dreamuser`.

### 4. Create a virtual environment and install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 5. Run the app

```bash
uvicorn app.main:app --reload
```

### 6. Open the API in your browser

Visit `http://localhost:8000/docs` for the interactive Swagger UI.

## API surface

| Method | Path | Purpose |
|--------|-----------|--------------------------------|
| GET    | `/entries` | List every saved dream entry   |
| POST   | `/entries` | Save a new dream (title, text) |

![Swagger UI showing both endpoints](docs/swagger.png)

## Roadmap

Working phase-by-phase through a written build plan. Currently in Phase 1.

- **Phase 1**: Web app (no AI). Persistence slice done; tests, templates, users, and auth still ahead.
- **Phase 2**: LLM-assisted interpretation and a motif index that surfaces recurring symbols across a user's dreams over time.
- **Phase 3**: Dockerize (app + Postgres, single-command startup).
- **Phase 4**: Deploy to AWS.

## License

[MIT](LICENSE)
