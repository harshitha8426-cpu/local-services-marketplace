# Local Services Marketplace

**An intermediate-level full-stack marketplace that connects customers with trusted local professionals to discover services, compare prices, book appointments, and share reviews.**

## 🎯 Problem Statement
Finding reliable local service providers and booking appointments can be difficult. This platform simplifies the process through a centralized marketplace.

## ✨ Key Features
- **Role-Based Authentication:** Customer, Provider, and Admin roles.
- **Provider Profiles:** Professional profiles and service catalogs.
- **Search & Filters:** Search by service, category, city, and price.
- **Appointment Booking:** Availability slots and conflict-safe bookings.
- **Booking Management:** Booking lifecycle and provider dashboard.
- **Reviews & Ratings:** Customers can review completed bookings.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Next.js + TypeScript | Frontend |
| FastAPI | Backend REST API |
| PostgreSQL | Database |
| SQLAlchemy | ORM and database management |
| Docker Compose | Local development |
| GitHub Actions | CI/CD and automated testing |

## 🏗️ Architecture

```text
Browser (Next.js + React)
          |
       HTTP/JSON
          |
       FastAPI
          |
     SQLAlchemy
          |
      PostgreSQL
```

## 📁 Project Structure

```text
local-services-marketplace/
├── frontend/       # Next.js application
├── backend/
│   ├── app/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── routers/
│   └── tests/
├── docker-compose.yml
└── README.md
```

## 🚀 Getting Started

**Run with Docker Compose:**

```bash
docker compose up --build
```

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |

## 🧪 Testing

```bash
# Backend
cd backend
python -m pytest

# Frontend
cd frontend
npm test
npm run build
```

## 🔐 Security
- JWT-based authentication.
- Bcrypt password hashing.
- Role-based access control.
- Booking and review ownership validation.
- Environment-based secrets and database credentials.
- Restricted CORS configuration.

## 🎓 Learning Outcomes
- Full-stack application development.
- REST API design and integration.
- Database modeling and transactions.
- Authentication and authorization.
- Docker-based development.
- Automated testing and CI/CD.
