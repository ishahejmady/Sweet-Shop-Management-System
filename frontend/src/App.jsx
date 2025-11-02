import React from "react";
import { Link, Outlet, useNavigate } from "react-router-dom";

export default function App() {
  const nav = useNavigate();
  const token = localStorage.getItem("token");

  const logout = () => {
    localStorage.removeItem("token");
    nav("/login");
  };

  return (
    <div style={{ padding: 20, fontFamily: "Arial" }}>
      <header style={{ display: "flex", gap: 10, marginBottom: 20 }}>
        <Link to="/">Home</Link>
        {!token && <Link to="/login">Login</Link>}
        {!token && <Link to="/register">Register</Link>}
        {token && <Link to="/admin">Admin Panel</Link>}
        {token && <button onClick={logout}>Logout</button>}
      </header>
      <hr />
      <Outlet />
    </div>
  );
}
