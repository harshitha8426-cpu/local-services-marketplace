"use client";

import { useEffect, useState } from "react";

const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

export default function Dashboard() {
  const [bookings, setBookings] = useState<any[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    const token = localStorage.getItem("access_token");
    if (!token) { setError("Sign in to view your bookings."); return; }
    fetch(`${apiUrl}/bookings`, {headers:{Authorization:`Bearer ${token}`}})
      .then(async r => { if (!r.ok) throw new Error("Could not load bookings"); return r.json(); })
      .then(setBookings)
      .catch(err => setError(err.message));
  }, []);

  return (
    <main className="section">
      <h1>My bookings</h1>
      {error && <p className="error" role="alert">{error}</p>}
      <div className="grid">
        {bookings.map(booking => (
          <article className="card" key={booking.id}>
            <h3>Booking #{booking.id}</h3>
            <p>Status: <strong>{booking.status}</strong></p>
            {booking.notes && <p>{booking.notes}</p>}
          </article>
        ))}
      </div>
    </main>
  );
}
