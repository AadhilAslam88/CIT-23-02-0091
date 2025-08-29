# CCS3308 – Virtualization & Containers: Assignment 1 Solution

A minimal two-service Docker web app with **Flask (web)** and **PostgreSQL (db)**. The database uses a **named volume** for persistence. The web service exposes endpoints, talks to the database over a user-defined network, and both services listen on their own ports.

---

## Deployment Requirements
- Docker (24+) and Docker Compose v2
- 2+ GB free disk space
- Linux/macOS/WSL recommended

## Application Description
- `web` (Flask) on port **5000**:
  - `/` increments and shows visit count (stateful via DB).
  - `/items` `GET` lists items, `POST` adds an item JSON: `{"text":"your text"}`.
  - `/health` readiness probe.
- `db` (Postgres) on port **5432** with a **persistent volume** `pgdata`.

## Network & Volume
- Network: `ccs3308-net` (user-defined bridge).
- Volume: `pgdata` (named, mounted at `/var/lib/postgresql/data`).

## Container Configuration
- `web`: built from `app/Dockerfile`, env vars provide DB connection.
- `db`: `postgres:16-alpine`, configured with `POSTGRES_*` env vars.
- Both services: `restart: unless-stopped`.

## Container List
| Container       | Image                 | Port   | Role                     |
|-----------------|-----------------------|--------|--------------------------|
| `ccs3308-web`   | built from `app`      | 5000   | Flask web API            |
| `ccs3308-db`    | postgres:16-alpine    | 5432   | PostgreSQL persistence   |

## Instructions

### 1) Prepare (build images, create network & volume)
```bash
./prepare-app.sh
```

### 2) Start (run all services; auto-restart on failure)
```bash
./start-app.sh
# The app is available at http://localhost:5000
```

### 3) Pause/Stop without losing data
```bash
./stop-app.sh
```

### 4) Remove everything (containers, images, volume & network)
> ⚠️ **This deletes the DB data volume.**
```bash
./remove-app.sh
```

### Access in a Browser
- Open **http://localhost:5000**

### Example Workflow
```bash
./prepare-app.sh
./start-app.sh
# interact with http://localhost:5000
./stop-app.sh
./remove-app.sh
```

## How It Meets the Requirements
- Two services on separate ports (`5000`, `5432`), each in its own container.
- Inter-service communication over `ccs3308-net`.
- Persistent state via named volume `pgdata` for PostgreSQL.
- Scripts provided for prepare/start/stop/remove.
- Optional `docker-compose.yaml` used to define the stack.
