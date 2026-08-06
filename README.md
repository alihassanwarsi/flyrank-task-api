# Task API

A simple CRUD API for managing to-do tasks, built with Python, FastAPI, and SQLite.

The API stores tasks in a SQLite database, so data remains available after the server restarts.

## Features

- Create a task
- View all tasks
- View one task
- Update a task
- Delete a task
- Input validation
- Swagger UI documentation
- SQLite database storage
- Data persistence across server restarts
- Automatic database and table creation
- Three example tasks seeded when the database is empty
- Safe parameterized SQL queries

## Installation

Clone the repository:

```bash
git clone https://github.com/alihassanwarsi/flyrank-task-api.git
cd flyrank-task-api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn main:app --reload
```

The API will run at:

```text
http://localhost:8000
```

Swagger UI is available at:

```text
http://localhost:8000/docs
```

## Database

This project uses SQLite because it stores the complete database in a single file and does not require a separate database server or manual setup.

The database file is named `tasks.db` and is created automatically when the application starts. The `tasks` table is also created automatically if it does not already exist.

If the table is empty, the application adds three example tasks. Restarting the server does not duplicate them, and tasks created through the API remain available after a restart.

The `tasks.db` file is included in `.gitignore`, so every fresh clone creates its own local database automatically.

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Show API information |
| GET | `/health` | Check API health |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get one task |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Example Request

```bash
curl -i http://localhost:8000/health
```

Example output:

```text
HTTP/1.1 200 OK
content-type: application/json

{"status":"ok"}
```

## Example SQL Query

The following query returns only completed tasks:

```sql
SELECT * FROM tasks WHERE done = 1;
```

I ran this query in DB Browser for SQLite, and it returned only the tasks whose `done` value was set to `1`.

All SQL queries that use user-provided values use parameter placeholders such as `?` instead of adding values directly into SQL strings.

## Database Browser

![SQLite database in DB Browser](screenshots/database-browser.png)

## Swagger UI

![Swagger UI](screenshots/swagger-ui.png)

## Start PostgreSQL with Docker

```bash
docker run --name taskdb -e POSTGRES_PASSWORD=dev -e POSTGRES_DB=tasks -p 5432:5432 -v taskdata:/var/lib/postgresql/data -d postgres:16
```

The PostgreSQL database runs in a Docker container named `taskdb` and stores its data in the `taskdata` volume.