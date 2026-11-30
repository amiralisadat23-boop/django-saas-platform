# Django SaaS Platform

A practical Django REST Framework starter for a multi-tenant SaaS product. It includes workspaces (tenants), subscription plans, subscriptions, JWT authentication, OpenAPI docs and PostgreSQL via Docker Compose.

## Features

- JWT access and refresh tokens
- Tenant/workspace ownership isolation
- Browse active subscription plans
- Create and manage subscriptions for owned workspaces
- Django admin
- OpenAPI schema and Swagger UI
- PostgreSQL + Docker Compose
- Basic API tests

> This is a starter project, not a production billing system. Payment-provider integration, tenant member invitations/roles, webhook verification, audit logs, rate limiting and production hardening are intentionally left as next steps. Subscription status is currently managed by the application/admin; no real payment is processed.

## Run locally with Docker

```bash
cp .env.example .env
docker compose up --build
```

API: http://localhost:8000/api/  
Swagger docs: http://localhost:8000/api/docs/  
Admin: http://localhost:8000/admin/

Create an admin user:

```bash
docker compose exec web python manage.py createsuperuser
```

## Run without Docker

Use Python 3.11+ and PostgreSQL, create a virtual environment, install dependencies, configure environment variables, then:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

For local SQLite development, set `DATABASE_URL=sqlite:///` in the environment. The default configuration uses PostgreSQL.

## Authentication

Obtain a token pair:

```http
POST /api/auth/token/
Content-Type: application/json

{"username": "your-user", "password": "your-password"}
```

Send the access token as `Authorization: Bearer <access>`. Refresh at `POST /api/auth/token/refresh/`.

## Main endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET, POST | `/api/tenants/` | List or create your workspaces |
| GET, PUT, PATCH, DELETE | `/api/tenants/{id}/` | Manage an owned workspace |
| GET | `/api/plans/` | List active plans |
| GET, POST | `/api/subscriptions/` | List or create subscriptions |
| GET, PATCH, DELETE | `/api/subscriptions/{id}/` | Manage an owned subscription |
| GET | `/api/schema/` | OpenAPI schema |
| GET | `/api/docs/` | Swagger UI |

## Tests

```bash
python manage.py test
```

Migrations are generated on first setup with `python manage.py makemigrations core` and applied with `python manage.py migrate`.

## License

MIT (see LICENSE).
