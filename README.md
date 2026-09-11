# Task API

A secure CRUD API for managing to-do tasks, built with Python, FastAPI, PostgreSQL, Docker, and Supabase Auth.

The project includes the original task-management API plus authentication with sign up, login, logout, JWT verification, protected routes, and Swagger UI bearer authorization.

## Assignment Progression

This repo bundles four sequential internship assignments, each building on the last:

- **a1-crud-api**: Basic CRUD API for tasks using SQLite
- **a2-database**: Migrated storage to PostgreSQL, with full CRUD over raw SQL
- **a3-docker**: Containerized the API and PostgreSQL with Docker Compose into a one-command stack
- **a4-auth**: Added Supabase authentication, JWT verification middleware, protected routes, and Swagger UI bearer auth

The sections below describe the final, fully-integrated version of the API.

## Features

### Task API

- Create a task
- View all tasks
- View one task
- Update a task
- Delete a task
- Input validation
- PostgreSQL database storage
- Automatic database and table creation
- Three example tasks seeded only when the table is empty
- Safe parameterized SQL queries
- Persistent data using a Docker volume

### Authentication

- Sign up with email and password
- Log in and receive an access token and refresh token
- Verify Supabase JWT access tokens
- Reject missing, malformed, invalid, or expired tokens
- Reusable FastAPI authentication dependency
- Protected profile and dashboard routes
- Protected logout route
- Swagger UI Bearer authentication with an Authorize button

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- Psycopg
- Supabase Auth
- JWT bearer authentication
- Docker
- Docker Compose
- Pydantic
- python-dotenv

## Environment Setup

Clone the repository:

```bash
git clone https://github.com/alihassanwarsi/flyrank-task-api.git
cd flyrank-task-api
```

Create your local `.env` file from `.env.example`.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

macOS or Linux:

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder values with your own configuration.

### Required Environment Variables

| Variable | Purpose |
|---|---|
| `POSTGRES_USER` | PostgreSQL username |
| `POSTGRES_PASSWORD` | PostgreSQL password |
| `POSTGRES_DB` | PostgreSQL database name |
| `DATABASE_URL` | PostgreSQL connection string for local development |
| `SUPABASE_URL` | Supabase project URL |
| `SUPABASE_KEY` | Supabase publishable key / legacy anon public key |

Do not use the Supabase secret key or `service_role` key for this project.

The real `.env` file is ignored by Git and must never be committed.

## Supabase Setup

Create a Supabase project and copy:

- Project URL
- Publishable key

For this internship practice project, email confirmation can be disabled in the Supabase Authentication email provider settings so a new account can log in immediately after signup.

## Run the Project

Start the complete stack with:

```bash
docker compose up --build
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Stop the stack with:

```bash
docker compose down
```

PostgreSQL data is stored in the `taskdata` Docker volume, so normal `docker compose down` does not delete the stored tasks.

> `docker compose down -v` removes the database volume and its data.

## Authentication Flow

The authentication flow is:

```text
User signs up or logs in
        ↓
Supabase authenticates the credentials
        ↓
Supabase returns a JWT access token
        ↓
Client sends:
Authorization: Bearer <access_token>
        ↓
FastAPI verifies the token with Supabase
        ↓
Protected route is allowed or rejected
```

Passwords are never stored or hashed by this API. Supabase Auth handles account storage, password hashing, and token generation.

## Authentication Endpoints

| Method | Endpoint | Purpose | Auth Required | Success |
|---|---|---|---|---|
| POST | `/auth/signup` | Create a user account | No | `201 Created` |
| POST | `/auth/login` | Log in and receive tokens | No | `200 OK` |
| POST | `/auth/logout` | Log out | Yes | `204 No Content` |
| GET | `/protected/profile` | View authenticated user profile | Yes | `200 OK` |
| GET | `/public/info` | View public information | No | `200 OK` |

An additional protected route demonstrates reuse of the same authentication dependency:

| Method | Endpoint | Purpose | Auth Required | Success |
|---|---|---|---|---|
| GET | `/protected/dashboard` | View protected dashboard | Yes | `200 OK` |

## Task Endpoints

| Method | Endpoint | Description | Success |
|---|---|---|---|
| GET | `/` | Show API information | `200 OK` |
| GET | `/health` | Check API health | `200 OK` |
| GET | `/tasks` | Get all tasks | `200 OK` |
| GET | `/tasks/{task_id}` | Get one task | `200 OK` |
| POST | `/tasks` | Create a task | `201 Created` |
| PUT | `/tasks/{task_id}` | Update a task | `200 OK` |
| DELETE | `/tasks/{task_id}` | Delete a task | `204 No Content` |

## Authentication Status Codes

| Status | Meaning |
|---|---|
| `200 OK` | Login or protected read succeeded |
| `201 Created` | Signup succeeded |
| `204 No Content` | Logout succeeded |
| `400 Bad Request` | Required signup/login input is missing or invalid |
| `401 Unauthorized` | Token is missing, malformed, invalid, expired, or login credentials are incorrect |

## Example: Sign Up

```bash
curl -i -X POST http://127.0.0.1:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
```

Expected status:

```text
HTTP/1.1 201 Created
```

## Example: Log In

```bash
curl -i -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
```

A successful response contains an `access_token` and `refresh_token`.

Never commit or publish real tokens.

## Example: Protected Profile

```bash
curl -i http://127.0.0.1:8000/protected/profile \
  -H "Authorization: Bearer <YOUR_ACCESS_TOKEN>"
```

A valid token returns the authenticated user's safe metadata.

A missing token returns `401 Unauthorized`.

A tampered, invalid, or expired token also returns `401 Unauthorized`.

## Swagger UI Authentication

Open:

```text
http://127.0.0.1:8000/docs
```

Use `POST /auth/login` to obtain an access token.

Then:

1. Click **Authorize**.
2. Paste the access token.
3. Authorize the request.
4. Open `GET /protected/profile`.
5. Click **Try it out** and **Execute**.

Protected routes display a lock icon because the API uses FastAPI's HTTP Bearer security scheme.

## Swagger Auth Screenshot

![Swagger UI Bearer authentication](screenshots/swagger-auth.png)

## PostgreSQL

The project uses PostgreSQL running in Docker.

The application automatically creates the `tasks` table if it is missing:

```sql
CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    done BOOLEAN NOT NULL DEFAULT FALSE
);
```

Three example tasks are inserted only when the table is empty.

All SQL queries containing values use parameterized placeholders.

## Verify PostgreSQL Data

View the table:

```bash
docker compose exec db psql -U postgres -d tasks -c "\dt"
```

View the rows:

```bash
docker compose exec db psql -U postgres -d tasks -c "SELECT * FROM tasks ORDER BY id;"
```

## PostgreSQL Screenshot

![PostgreSQL tasks table](screenshots/postgres-data.png)

## Data Persistence

To verify persistence:

```bash
docker compose down
docker compose up -d
```

After the stack starts again:

```bash
curl -i http://127.0.0.1:8000/tasks
```

The existing task rows remain available because PostgreSQL stores its data in a Docker volume.

## Security Notes

- Passwords are handled by Supabase Auth and are not stored by this API.
- Protected routes require a Bearer access token.
- Tokens are verified with Supabase before protected route logic runs.
- The same reusable FastAPI dependency protects multiple routes.
- `.env` is git-ignored.
- `.env.example` contains placeholders only.
- Real Supabase keys, passwords, and JWTs must not be committed to GitHub.
- Do not use a Supabase secret key or `service_role` key in this project.
