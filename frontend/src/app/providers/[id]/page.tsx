"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";

const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

export default function ProviderPage() {
  const { id } = useParams<{ id: string }>();
  const [provider, setProvider] = useState<any>(null);
  const [services, setServices] = useState<any[]>([]);
  const [slots, setSlots] = useState<any[]>([]);
  const [message, setMessage] = useState("");

  useEffect(() => {
    Promise.all([
      fetch(`${apiUrl}/providers/${id}`).then(r => r.json()),
      fetch(`${apiUrl}/services/provider/${id}`).then(r => r.json()),
      fetch(`${apiUrl}/availability/provider/${id}`).then(r => r.json()),
    ]).then(([p, s, a]) => { setProvider(p); setServices(s); setSlots(a); });
  }, [id]);

  async function book(serviceId: number, slotId: number) {
    const token = localStorage.getItem("access_token");
    if (!token) { setMessage("Sign in or register before booking."); return; }
    const response = await fetch(`${apiUrl}/bookings`, {
      method: "POST",
      headers: {"Content-Type":"application/json", Authorization:`Bearer ${token}`},
      body: JSON.stringify({service_id:serviceId, slot_id:slotId}),
    });
    setMessage(response.ok ? "Booking requested successfully." : "Booking could not be created.");
  }

  if (!provider) return <main className="section"><p>Loading provider...</p></main>;
  return (
    <main className="section">
      <h1>{provider.business_name}</h1>
      <p className="muted">{provider.category} · {provider.city}</p>
      <p>{provider.description}</p>
      <h2>Services</h2>
      <div className="grid">
        {services.map(service => (
          <article className="card" key={service.id}>
            <h3>{service.name}</h3>
            <p>{service.description}</p>
            <strong>${service.price}</strong>
            {slots.map(slot => (
              <button className="btn btn-primary" key={slot.id} onClick={() => book(service.id, slot.id)}
                style={{display:"block", marginTop:12}}>
                Book {new Date(slot.starts_at).toLocaleString()}
              </button>
            ))}
          </article>
        ))}
      </div>
      {message && <p role="status">{message}</p>}
    </main>
  );
}
