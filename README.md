# Task API

A CRUD API for managing to-do tasks, built with Python, FastAPI, PostgreSQL, and Docker.

The API and PostgreSQL database run together with Docker Compose, and task data remains available after the containers are stopped and recreated.

## Features

- Create a task
- View all tasks
- View one task
- Update a task
- Delete a task
- Input validation
- Swagger UI documentation
- PostgreSQL database storage
- Automatic database and table creation
- Three example tasks seeded only when the table is empty
- Safe parameterized SQL queries
- Dockerized API and database
- Persistent data using a Docker volume
- One-command startup with Docker Compose

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- Psycopg
- Docker
- Docker Compose

## Run the Project

Clone the repository:

```bash
git clone https://github.com/alihassanwarsi/flyrank-task-api.git
cd flyrank-task-api
```

Create the environment file.

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

On macOS or Linux:

```bash
cp .env.example .env
```

Start the API and PostgreSQL database:

```bash
docker compose up --build
```

The API will run at:

```text
http://127.0.0.1:8000
```

Swagger UI will be available at:

```text
http://127.0.0.1:8000/docs
```

Stop the stack:

```bash
docker compose down
```

The PostgreSQL data is stored in a Docker volume, so it remains available after the containers are removed and started again.

## Environment Variables

The required variables are listed in `.env.example`.

| Variable | Purpose |
|---|---|
| `POSTGRES_USER` | PostgreSQL username |
| `POSTGRES_PASSWORD` | PostgreSQL password |
| `POSTGRES_DB` | PostgreSQL database name |
| `DATABASE_URL` | PostgreSQL connection string |

The real `.env` file is included in `.gitignore` and should never be committed.

## Database

The project uses PostgreSQL running inside a Docker container.

When the API starts, it automatically creates the `tasks` table if it does not already exist:

```sql
CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    done BOOLEAN NOT NULL DEFAULT FALSE
);
```

If the table is empty, the application inserts three example tasks. Restarting the API does not duplicate them.

All CRUD operations use PostgreSQL, and SQL queries containing values use parameterized placeholders instead of building SQL strings directly.

## API Endpoints

| Method | Endpoint | Description | Success Status |
|---|---|---|---|
| GET | `/` | Show API information | `200 OK` |
| GET | `/health` | Check API health | `200 OK` |
| GET | `/tasks` | Get all tasks | `200 OK` |
| GET | `/tasks/{task_id}` | Get one task | `200 OK` |
| POST | `/tasks` | Create a task | `201 Created` |
| PUT | `/tasks/{task_id}` | Update a task | `200 OK` |
| DELETE | `/tasks/{task_id}` | Delete a task | `204 No Content` |

Unknown task IDs return `404 Not Found`, and invalid request bodies return a JSON validation error.

## Example Request

```bash
curl -i http://127.0.0.1:8000/tasks
```

Example output:

```text
HTTP/1.1 200 OK
content-type: application/json

[
  {
    "id": 1,
    "title": "Complete internship assignment",
    "done": false
  },
  {
    "id": 2,
    "title": "Review FastAPI concepts",
    "done": true
  },
  {
    "id": 3,
    "title": "Update GitHub repository",
    "done": false
  }
]
```

## Verify the PostgreSQL Data

View the tables:

```bash
docker compose exec db psql -U postgres -d tasks -c "\dt"
```

View all tasks:

```bash
docker compose exec db psql -U postgres -d tasks -c "SELECT * FROM tasks ORDER BY id;"
```

## Data Persistence

The `taskdata` Docker volume stores the PostgreSQL data.

To verify persistence:

```bash
docker compose down
docker compose up -d
```

After the stack starts again, request the tasks:

```bash
curl -i http://127.0.0.1:8000/tasks
```

The existing rows will still be available.

> Running `docker compose down -v` also removes the database volume and its stored data.

## PostgreSQL Data

![PostgreSQL tasks table](screenshots/postgres-data.png)

## Swagger UI

![Swagger UI](screenshots/swagger-ui.png)
