from datetime import datetime, timedelta


def register(client, name, email, role="customer"):
    response = client.post("/api/v1/auth/register", json={
        "name": name,
        "email": email,
        "password": "test-password-123",
        "role": role,
    })
    assert response.status_code == 201
    return response.json()


def test_register_and_login(client):
    register(client, "Customer", "customer@example.com")
    response = client.post("/api/v1/auth/login", json={
        "email": "customer@example.com",
        "password": "test-password-123",
    })
    assert response.status_code == 200
    assert response.json()["access_token"]


def test_provider_profile_service_availability_and_booking(client):
    provider = register(client, "Provider", "provider@example.com", "provider")
    provider_headers = {"Authorization": f"Bearer {provider['access_token']}"}

    profile = client.post("/api/v1/providers/me", headers=provider_headers, json={
        "business_name": "Bright Home Services",
        "description": "Reliable home cleaning and maintenance.",
        "city": "Seattle",
        "category": "Cleaning",
        "phone": "555-0100",
    })
    assert profile.status_code == 200

    service = client.post("/api/v1/services", headers=provider_headers, json={
        "name": "Deep Cleaning",
        "description": "A complete deep-clean visit.",
        "price": 120,
        "duration_minutes": 120,
    })
    assert service.status_code == 200

    starts = datetime.utcnow() + timedelta(days=1)
    slot = client.post("/api/v1/availability", headers=provider_headers, json={
        "starts_at": starts.isoformat(),
        "ends_at": (starts + timedelta(minutes=120)).isoformat(),
    })
    assert slot.status_code == 200

    customer = register(client, "Customer", "customer@example.com")
    customer_headers = {"Authorization": f"Bearer {customer['access_token']}"}
    booking = client.post("/api/v1/bookings", headers=customer_headers, json={
        "service_id": service.json()["id"],
        "slot_id": slot.json()["id"],
    })
    assert booking.status_code == 200

    repeated = client.post("/api/v1/bookings", headers=customer_headers, json={
        "service_id": service.json()["id"],
        "slot_id": slot.json()["id"],
    })
    assert repeated.status_code == 409
