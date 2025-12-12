# Django Events API

Django REST API for Event Management — create, manage, and register for events.

## Features

- Event CRUD operations (Create, Read, Update, Delete)
- User registration and authentication (Token-based)
- Event registration for users
- Filtering, search, and sorting
- Email notifications on registration
- API documentation (Swagger UI)
- Docker support

## Quick Start

### Using uv (recommended)

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

### Using Docker

```bash
docker compose up --build
docker compose exec web uv run python manage.py migrate
```

The API will be available at http://localhost:8000

## API Documentation

Interactive Swagger UI: http://localhost:8000/api/docs/

## API Endpoints

### Authentication

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/api/users/register/` | Register new user | No |
| POST | `/api/users/login/` | Login and get token | No |

### Events

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/events/` | List all events | No |
| POST | `/api/events/` | Create event | Yes |
| GET | `/api/events/{id}/` | Get event details | No |
| PUT/PATCH | `/api/events/{id}/` | Update event | Yes (organizer only) |
| DELETE | `/api/events/{id}/` | Delete event | Yes (organizer only) |
| POST | `/api/events/{id}/register/` | Register for event | Yes |

## Usage Examples

### Register a new user

```bash
curl -X POST http://localhost:8000/api/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "email": "john@example.com",
    "password": "securepass123",
    "password_confirm": "securepass123"
  }'
```

Response:
```json
{
  "user": {
    "id": 1,
    "username": "john",
    "email": "john@example.com"
  },
  "token": "a1b2c3d4e5f6..."
}
```

### Login

```bash
curl -X POST http://localhost:8000/api/users/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "password": "securepass123"
  }'
```

### Create an event

```bash
curl -X POST http://localhost:8000/api/events/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token a1b2c3d4e5f6..." \
  -d '{
    "title": "Python Meetup",
    "description": "Monthly Python developers meetup",
    "date": "2025-02-15T18:00:00Z",
    "location": "Kyiv, Ukraine"
  }'
```

### Register for an event

```bash
curl -X POST http://localhost:8000/api/events/1/register/ \
  -H "Authorization: Token a1b2c3d4e5f6..."
```

## Filtering, Search & Sorting

### Filter by fields

```bash
# Filter by title (case-insensitive)
GET /api/events/?title=python

# Filter by location
GET /api/events/?location=kyiv

# Filter by date range
GET /api/events/?date_from=2025-01-01&date_to=2025-12-31
```

### Search

```bash
# Search in title and description
GET /api/events/?search=conference
```

### Sorting

```bash
# Sort by date (default: newest first)
GET /api/events/?ordering=date      # oldest first
GET /api/events/?ordering=-date     # newest first
GET /api/events/?ordering=title     # alphabetically
```

## Authentication

All endpoints that modify data require token authentication.

Include the token in the `Authorization` header:

```
Authorization: Token <your-token>
```

## Environment Variables

Create a `.env` file based on `.env.example`:

| Variable | Description | Default |
|----------|-------------|---------|
| `DEBUG` | Debug mode | `True` |
| `SECRET_KEY` | Django secret key | dev key |
| `ALLOWED_HOSTS` | Allowed hosts | `localhost,127.0.0.1` |
| `EMAIL_BACKEND` | Email backend | console |

## Development

```bash
# Run tests
uv run pytest

# Run tests with coverage
uv run pytest --cov

# Lint code
uv run ruff check .

# Format code
uv run ruff format .
```

## Project Structure

```
├── config/             # Django settings, urls
├── apps/
│   ├── users/          # User registration & auth
│   └── events/         # Events management
├── Dockerfile
├── compose.yml
└── pyproject.toml
```

## Tech Stack

- Python 3.12+
- Django 5.1+
- Django REST Framework 3.15+
- SQLite (development)
- Docker
