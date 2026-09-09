# DreamBoat

A dream journal web app in progress. Backend persistence and a working Jinja2 + HTMX frontend for logging and viewing dreams, demoable directly in the browser. Users, authentication, and LLM-assisted reflection are still ahead.

This is a personal portfolio project, built phase-by-phase from a written build plan.

![The DreamBoat homepage: a form for logging a dream, with saved entries listed below](docs/app.png)

## Status

**What works today**

- FastAPI app running under Uvicorn
- `GET /health` — dependency-free liveness check
- `GET /` — renders a live page of saved dreams from PostgreSQL, with a form to log a new one
- `POST /entries` accepts a dream (title, text) and persists it to PostgreSQL (JSON API)
- `POST /entries/form` accepts the same via an HTMX form submission, returning a rendered HTML row instead of JSON, appended to the page with no reload
- `GET /entries` returns every saved entry
- Explicit response type annotations on the JSON entry routes
- Layered architecture: `web` -> `service` -> `data`
- Postgres round-trip verified through Swagger UI and the live page
- Automated test suite (pytest + FastAPI TestClient) covering both JSON entry endpoints — 2/2 passing

**Not built yet**

- Users, authentication, and per-user data
- Alembic migrations (currently using `SQLModel.metadata.create_all` for dev)
- Test isolation (tests currently run against the dev database)
- LLM-assisted dream interpretation and motif tracking

## Stack

- **FastAPI + Uvicorn**: backend and dev server
- **SQLModel**: one abstraction covering both ORM rows and validation
- **PostgreSQL**: persistence
- **Pydantic**: request/response validation, bundled with FastAPI
- **python-dotenv**: local env var loading
- **Jinja2 + HTMX**: server-rendered frontend; HTMX handles the no-reload form submission
- **python-multipart**: form-data parsing, required by FastAPI's `Form()`

## Architecture

```
app/
├── main.py              # FastAPI app entrypoint
├── web/                 # HTTP routing (thin, no business logic)
│   ├── dream_routes.py
│   └── templating.py    # Jinja2Templates setup, shared by main.py and dream_routes.py
├── service/              # Business logic
│   └── dream_service.py
├── data/                 # Database access
│   ├── database.py      # engine + session
│   ├── models.py        # SQLModel table definitions
│   └── schema.py        # request/response schemas
├── template/             # Jinja2 HTML templates
│   ├── index.html
│   └── dream_row.html   # single-row fragment returned to HTMX
└── static/               # served as-is via StaticFiles (htmx.min.js)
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

### 6. Open the app

Visit `http://localhost:8000` for the dream journal itself.

Visit `http://localhost:8000/docs` for the interactive Swagger UI (JSON API).


## API surface

| Method | Path | Purpose |
|--------|-----------|--------------------------------|
| GET    | `/health`  | Liveness check (no dependencies)|
| GET    | `/` | Live page of saved dreams, with a submission form |
| GET    | `/entries` | List every saved dream entry (JSON) |
| POST   | `/entries` | Save a new dream (JSON API) |
| POST   | `/entries/form` | Save a new dream via HTMX form submission (returns HTML) |

![Swagger UI showing the JSON API and HTML form endpoints](docs/swagger.png)

## Roadmap

Working phase-by-phase through a written build plan. Currently in Phase 1.

- **Phase 1**: Web app (no AI). Persistence, tests, response contracts, and the Jinja2+HTMX frontend done; users and auth still ahead.
- **Phase 2**: LLM-assisted interpretation and a motif index that surfaces recurring symbols across a user's dreams over time.
- **Phase 3**: Dockerize (app + Postgres, single-command startup).
- **Phase 4**: Deploy to AWS.

## License

[MIT](LICENSE)
