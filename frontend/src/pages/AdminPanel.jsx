import React, { useEffect, useState } from "react";
import { getSweets, createSweet, deleteSweet, restockSweet } from "../api";

export default function AdminPanel() {
  const [sweets, setSweets] = useState([]);
  const [form, setForm] = useState({
    name: "",
    category: "",
    price: "",
    quantity: "",
  });

  const loadSweets = async () => {
    const res = await getSweets();
    setSweets(res.data);
  };

  useEffect(() => {
    loadSweets();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    await createSweet(form);
    setForm({ name: "", category: "", price: "", quantity: "" });
    loadSweets();
  };

  return (
    <div>
      <h2>Admin Panel</h2>
      <form onSubmit={handleSubmit}>
        <input
          placeholder="Name"
          value={form.name}
          onChange={(e) => setForm({ ...form, name: e.target.value })}
        />
        <input
          placeholder="Category"
          value={form.category}
          onChange={(e) => setForm({ ...form, category: e.target.value })}
        />
        <input
          placeholder="Price"
          type="number"
          value={form.price}
          onChange={(e) => setForm({ ...form, price: e.target.value })}
        />
        <input
          placeholder="Quantity"
          type="number"
          value={form.quantity}
          onChange={(e) => setForm({ ...form, quantity: e.target.value })}
        />
        <button type="submit">Add Sweet</button>
      </form>

      <h3>Current Sweets</h3>
      <ul>
        {sweets.map((s) => (
          <li key={s.id}>
            {s.name} - {s.quantity}
            <button onClick={() => restockSweet(s.id, 5)}>Restock +5</button>
            <button onClick={() => deleteSweet(s.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
}
