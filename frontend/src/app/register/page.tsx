"use client";

import { useState } from "react";

const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

export default function RegisterPage() {
  const [message, setMessage] = useState("");

  async function submit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const response = await fetch(`${apiUrl}/auth/register`, {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({
        name: form.get("name"),
        email: form.get("email"),
        password: form.get("password"),
        role: form.get("role"),
      }),
    });
    const data = await response.json();
    if (!response.ok) {
      setMessage(data.detail || "Registration failed");
      return;
    }
    localStorage.setItem("access_token", data.access_token);
    localStorage.setItem("user", JSON.stringify(data.user));
    setMessage("Account created successfully.");
  }

  return (
    <main className="section">
      <h1>Create an account</h1>
      <form className="form" onSubmit={submit}>
        <input name="name" placeholder="Full name" required minLength={2} />
        <input name="email" type="email" placeholder="Email" required />
        <input name="password" type="password" placeholder="Password (8+ characters)" required minLength={8} />
        <select name="role" aria-label="Account role">
          <option value="customer">Customer</option>
          <option value="provider">Service provider</option>
        </select>
        <button className="btn btn-primary" type="submit">Create account</button>
      </form>
      {message && <p role="status">{message}</p>}
    </main>
  );
}
