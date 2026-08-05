# Task API

A simple CRUD API for managing to-do tasks, built with Python and FastAPI.

The API stores tasks in memory, so all changes are lost when the server restarts.

## Features

- Create a task
- View all tasks
- View one task
- Update a task
- Delete a task
- Input validation
- Swagger UI documentation

## Installation

Clone the repository:

```bash
git clone https://github.com/alihassanwarsiflyrank-task-api.git
cd flyrank-task-api
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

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

Swagger UI:

```text
http://localhost:8000/docs
```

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
content-length: 15
content-type: application/json

{"status":"ok"}
```

## Swagger UI

![Swagger UI](screenshots/swagger-ui.png)