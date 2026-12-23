# FastAPI User Management API

A polished beginner-friendly portfolio project built with FastAPI and SQLAlchemy. It demonstrates JWT authentication, password hashing, paginated user listings, profile management, and PostgreSQL/SQLite database support.

## Features

- JWT-based registration and login
- Argon2 password hashing
- Protected routes using Bearer tokens
- User profile lookup, update, search, pagination, and account deletion
- FastAPI automatic Swagger UI and ReDoc documentation
- SQLAlchemy database support for PostgreSQL or SQLite
- Pydantic request and response validation
- Database health and status endpoints
- Automatic table creation for local development

## Technology Stack

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- PostgreSQL or SQLite
- PyJWT
- Argon2
- python-dotenv
- Uvicorn

## Project Structure

```text
.
├── config/
│   └── database.py       # Database engine and session setup
├── core/
│   ├── dependencies.py   # JWT authentication dependency
│   └── security.py       # Password hashing and JWT helpers
├── models/
│   └── users.py          # SQLAlchemy User model
├── routes/
│   ├── auth.py           # Registration and login routes
│   └── users.py          # Protected user routes
├── schemas/
│   └── users.py          # Pydantic create and response schemas
├── main.py               # FastAPI application entry point
└── pyproject.toml        # Poe task configuration
```

## Prerequisites

- Python 3.10 or newer
- PostgreSQL (optional; SQLite is used by default)
- `pip` or another Python package installer

## Installation

1. Clone the repository and enter the project directory:

```bash
git clone <repository-url>
cd FastAPI
```

2. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

3. Install the required packages:

```bash
python -m pip install -e ".[dev]"
```

## Database Configuration

Copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

SQLite is used by default, so no database server is required for local development:

```text
DATABASE_URL=sqlite:///./fastapi.db
```

For PostgreSQL, set a SQLAlchemy PostgreSQL URL:

```text
DATABASE_URL=postgresql+psycopg2://USER:PASSWORD@HOST:5432/DATABASE
```

Set `JWT_SECRET_KEY` to a long random value. Never commit `.env` or production credentials.

## Running the Application

The project includes a Poe task named `start`:

```bash
poe start
```

You can also run Uvicorn directly:

```bash
uvicorn main:app --reload
```

The API will be available at:

- Application: <http://127.0.0.1:8000>
- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Welcome message |
| `GET` | `/health` | Basic service health check |
| `GET` | `/status` | Check the database connection |
| `POST` | `/auth/register` | Register a user |
| `POST` | `/auth/login` | Log in and receive a JWT |
| `GET` | `/auth/me` | Get the authenticated user |
| `GET` | `/users/` | Search and list users with pagination |
| `GET` | `/users/me` | Get the current user profile |
| `GET` | `/users/{user_id}` | Get a user by ID |
| `PUT` | `/users/me` | Update the current user profile |
| `DELETE` | `/users/me` | Delete the current user account |

## Authentication

Register a user:

```bash
curl -X POST "http://127.0.0.1:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "Ada",
    "lastName": "Lovelace",
    "email": "ada@example.com",
    "password": "strong-password",
    "age": 36
  }'
```

Log in to receive an access token:

```bash
curl -X POST "http://127.0.0.1:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "ada@example.com",
    "password": "strong-password"
  }'
```

Use the returned token in protected requests:

```bash
curl "http://127.0.0.1:8000/users/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

Tokens expire after 30 minutes by default. This can be changed with `JWT_ACCESS_TOKEN_EXPIRE_MINUTES`.

## Development Notes

- Passwords are hashed with Argon2 and are never stored in plain text.
- Protected endpoints require `Authorization: Bearer <token>`.
- The included SQLite default is intended for local learning and development.
- SQLAlchemy `create_all` creates missing tables; use a migration tool before changing schemas in production.
