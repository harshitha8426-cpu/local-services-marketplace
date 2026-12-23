# Local Services Marketplace

A full-stack marketplace for discovering local professionals, comparing services, booking appointments, and leaving reviews.

## Technology

- **Next.js + TypeScript:** responsive web UI
- **FastAPI:** typed REST API and authentication
- **PostgreSQL:** relational production database
- **SQLAlchemy:** database models and transactions
- **Docker Compose:** reproducible local infrastructure
- **GitHub Actions:** automated tests and builds

## MVP features

- Customer, provider, and admin roles
- Provider profiles and service catalogs
- Search, category, city, and price filtering
- Availability slots and conflict-safe bookings
- Booking lifecycle and provider dashboard
- Reviews after completed bookings

## Architecture

```text
Browser
  |
  | HTTP/JSON
  v
Next.js server + React UI
  |
  | /api/v1 proxy
  v
FastAPI
  |
  | SQLAlchemy
  v
PostgreSQL
```

## Local development

```bash
docker compose up --build
```

- Frontend: http://localhost:3000
- API: http://localhost:8000
- API docs: http://localhost:8000/docs

For manual setup, copy `.env.example` files, install dependencies, and run the backend and frontend separately.

## API overview

| Method | Path | Purpose |
|---|---|---|
| POST | `/api/v1/auth/register` | Register a user |
| POST | `/api/v1/auth/login` | Obtain an access token |
| GET | `/api/v1/providers` | Search providers |
| POST | `/api/v1/providers/me` | Create or update a provider profile |
| POST | `/api/v1/services` | Add a service |
| GET | `/api/v1/services/provider/{provider_id}` | List provider services |
| POST | `/api/v1/availability` | Add an availability slot |
| POST | `/api/v1/bookings` | Create a booking |
| PATCH | `/api/v1/bookings/{id}/status` | Change a booking status |
| POST | `/api/v1/reviews` | Review a completed booking |

See `/docs` for request and response schemas.

## Authentication

Registration returns a signed bearer token. Send it on protected requests:

```http
Authorization: Bearer <access_token>
```

JWT secrets and database passwords must be supplied through environment variables in production. Do not commit real secrets.

## Security and authorization

- Passwords are hashed with bcrypt.
- Protected endpoints validate JWT signatures and expiration.
- Provider actions require the `provider` role.
- Customer bookings require the `customer` role.
- Booking and review ownership is checked against the authenticated user.
- PostgreSQL unique constraints prevent duplicate availability slots and duplicate booking/review records.
- CORS is restricted by the `CORS_ORIGINS` setting.

## Folder structure

```text
frontend/src/app/       Next.js routes and pages
frontend/src/components Reusable UI components
backend/app/core/       Configuration, database, security
backend/app/models/     SQLAlchemy entities
backend/app/schemas/    Pydantic request and response models
backend/app/routers/    REST API modules
backend/tests/          API and domain tests
```

## Testing

```bash
cd backend
python -m pytest
```

```bash
cd frontend
npm test
npm run build
```
