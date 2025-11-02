import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000/api", // your FastAPI backend URL
});

API.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Auth
export const register = (data) => API.post("/auth/register", data);
export const login = (username, password) =>
  API.post("/auth/login", new URLSearchParams({ email, password }));

// Sweets
export const getSweets = () => API.get("/sweets");
export const purchaseSweet = (id) => API.post(`/sweets/${id}/purchase`);
export const createSweet = (data) => API.post("/sweets", data);
export const deleteSweet = (id) => API.delete(`/sweets/${id}`);
export const restockSweet = (id, amount) =>
  API.post(`/sweets/${id}/restock`, { amount });
