"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

type Provider = {
  id: number;
  business_name: string;
  description: string;
  city: string;
  category: string;
  average_rating: number;
  review_count: number;
};

export default function Home() {
  const [providers, setProviders] = useState<Provider[]>([]);
  const [q, setQ] = useState("");
  const [city, setCity] = useState("");
  const [error, setError] = useState("");

  async function search() {
    setError("");
    const params = new URLSearchParams();
    if (q) params.set("q", q);
    if (city) params.set("city", city);
    try {
      const response = await fetch(`${apiUrl}/providers?${params}`);
      if (!response.ok) throw new Error("Could not load providers");
      setProviders(await response.json());
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not load providers");
    }
  }

  useEffect(() => { search(); }, []);

  return (
    <>
      <nav className="nav">
        <Link className="brand" href="/">LocalServices</Link>
        <div className="nav-actions">
          <Link className="btn btn-secondary" href="/dashboard">Sign in</Link>
          <Link className="btn btn-primary" href="/register">Join as provider</Link>
        </div>
      </nav>
      <main>
        <section className="hero">
          <h1>Find trusted local help, when you need it.</h1>
          <p>Compare professionals, check availability, and book with confidence.</p>
          <form className="search" onSubmit={(event) => { event.preventDefault(); search(); }}>
            <input aria-label="Service or provider" placeholder="What do you need?" value={q} onChange={(e) => setQ(e.target.value)} />
            <input aria-label="City" placeholder="City" value={city} onChange={(e) => setCity(e.target.value)} />
            <button className="btn btn-primary" type="submit">Search</button>
          </form>
        </section>
        <section className="section">
          <h2>Available professionals</h2>
          {error && <p className="error" role="alert">{error}</p>}
          <div className="grid">
            {providers.map((provider) => (
              <article className="card" key={provider.id}>
                <h3>{provider.business_name}</h3>
                <p className="muted">{provider.category} · {provider.city}</p>
                <p>{provider.description}</p>
                <p><strong>{provider.average_rating || "New"}</strong> · {provider.review_count} reviews</p>
                <Link className="btn btn-primary" href={`/providers/${provider.id}`}>View profile</Link>
              </article>
            ))}
            {!providers.length && !error && <p className="muted">No providers match this search yet.</p>}
          </div>
        </section>
      </main>
    </>
  );
}
