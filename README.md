# SyncroTable

SyncroTable is a multi-tenant restaurant automation SaaS platform. It includes a frontend Single Page Application (React PWA) and a backend service (FastAPI).

## Architecture

*   **Backend:** Python 3.12+ with FastAPI. Clean architecture principles.
*   **Frontend:** React 18+ with Tailwind CSS via Vite (PWA).
*   **Database:** PostgreSQL with SQLAlchemy 2.0 (Async).
*   **Real-time / Cache:** Redis.

## Multi-tenant Logic

This platform uses a shared database for logical isolation. Every tenant-specific table includes `organization_id` and `restaurant_id`. Requests must include `X-Restaurant-ID` in the headers to properly scope queries.

## Running the Application locally with Docker

Ensure you have Docker and Docker Compose installed.

### Start the Services

```bash
docker-compose up --build -d
```

This will spin up:

*   **PostgreSQL** database on port 5432.
*   **Redis** server on port 6379.
*   **FastAPI** backend on port 8000.

### Seed Database

Run the seeder to populate sample organizations, restaurants and products:

```bash
docker-compose exec backend python seed.py
```

### Running Frontend

To run the frontend locally outside of Docker:

```bash
cd frontend
npm install
npm run dev &
```

### Accessing the API Docs

You can access the generated Swagger documentation at: [http://localhost:8000/docs](http://localhost:8000/docs)
