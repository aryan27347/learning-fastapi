# FastAPI User Management API

A learning project built with FastAPI and SQLAlchemy that provides basic CRUD operations for users stored in a PostgreSQL database.

## Features

- FastAPI application with automatic interactive API documentation
- PostgreSQL database connection through SQLAlchemy
- User create, read, update, and delete operations
- Pydantic request and response schemas
- Database startup check endpoint
- Automatic creation of the `users` table

## Technology Stack

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- PostgreSQL
- Uvicorn

## Project Structure

```text
.
├── config/
│   └── database.py       # PostgreSQL engine and database session setup
├── models/
│   └── users.py          # SQLAlchemy User model
├── routes/
│   └── users.py          # User API routes
├── schemas/
│   └── users.py          # Pydantic create and response schemas
├── main.py               # FastAPI application entry point
└── pyproject.toml        # Poe task configuration
```

## Prerequisites

- Python 3.10 or newer
- A PostgreSQL database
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
python -m pip install fastapi sqlalchemy psycopg2-binary pydantic uvicorn poethepoet
```

## Database Configuration

The database connection is configured in `config/database.py` with the `DB_URL` variable. Replace it with a valid PostgreSQL SQLAlchemy URL before starting the application:

```python
DB_URL = "postgresql+psycopg2://USER:PASSWORD@HOST:5432/DATABASE"
```

Example:

```text
postgresql+psycopg2://postgres:password@localhost:5432/learnfastapi
```

Do not commit real database credentials. For a production or shared environment, move the connection URL to an environment variable and load it securely.

When the application starts, SQLAlchemy creates the `users` table if it does not already exist.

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
| `GET` | `/status` | Check the PostgreSQL connection |
| `GET` | `/users/` | List all users |
| `GET` | `/users/get/{user_id}` | Get a user by ID |
| `POST` | `/users/add` | Create a user |
| `PUT` | `/users/update/{user_id}` | Update a user |
| `DELETE` | `/users/delete/{user_id}` | Delete a user |

## User Payload

Create and update requests use the following JSON shape:

```json
{
  "firstName": "Ada",
  "lastName": "Lovelace",
  "email": "ada@example.com",
  "age": 36
}
```

Example create request:

```bash
curl -X POST "http://127.0.0.1:8000/users/add" \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "Ada",
    "lastName": "Lovelace",
    "email": "ada@example.com",
    "age": 36
  }'
```

## Development Notes

- The application title is `Learning FastAPI`.
- API route errors are currently returned as JSON error objects rather than raised HTTP exceptions.
- The project has no test suite or dependency lock file yet.
