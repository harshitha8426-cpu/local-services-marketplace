# Interview Preparation

## Architecture

- Why is FastAPI suitable for this API?
- How does Next.js communicate with the backend?
- Why use PostgreSQL instead of a document database?
- How would you scale provider search?
- How would you deploy the frontend and backend separately?

## Database

- Explain the relationship between providers, services, availability, and bookings.
- Why is `slot_id` unique on bookings?
- How would you prevent overbooking under concurrent requests?
- How would you make provider search location-aware?

## API and security

- How does JWT authentication work?
- Where should authorization checks live?
- Why is password hashing not encryption?
- How can role-based access be enforced consistently?
- How would you add refresh tokens safely?

## Debugging scenarios

- A provider profile updates but the UI still shows old data.
- Two customers book the final slot at the same time.
- A user can view another user's bookings.
- A review is submitted before a booking is completed.
- The frontend builds but cannot reach the API in Docker.

## Improvements

- Add Redis caching and read replicas for search.
- Use database transactions and row locking for booking concurrency.
- Add Stripe or another payment provider after confirming requirements.
- Add geospatial queries with PostGIS.
- Add notifications, auditing, and a moderation queue.
