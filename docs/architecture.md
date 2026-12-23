# System Architecture

```mermaid
flowchart LR
  Browser[Customer and provider browser] --> Next[Next.js UI]
  Next -->|JSON and bearer JWT| API[FastAPI REST API]
  API --> Auth[Authentication and authorization]
  API --> Domain[Provider, booking, and review services]
  Domain --> DB[(PostgreSQL)]
  API --> Logs[Application logs]
```

## Data flow

1. The browser submits a registration or login request to FastAPI.
2. FastAPI validates input, hashes or verifies credentials, and issues a signed JWT.
3. Protected requests send the JWT in the Authorization header.
4. FastAPI resolves the user and checks role and ownership permissions.
5. SQLAlchemy commits the transaction and FastAPI returns typed JSON.

## Core entities

- `User`: authentication identity and role
- `ProviderProfile`: public provider profile
- `Service`: provider service and price
- `AvailabilitySlot`: time period that can be booked once
- `Booking`: customer-to-provider service reservation
- `Review`: customer rating tied to a completed booking
