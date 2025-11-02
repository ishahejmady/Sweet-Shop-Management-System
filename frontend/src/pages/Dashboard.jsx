import React, { useEffect, useState } from "react";
import { getSweets, purchaseSweet } from "../api";
import SweetCard from "../components/SweetCard";

export default function Dashboard() {
  const [sweets, setSweets] = useState([]);

  const loadSweets = async () => {
    const res = await getSweets();
    setSweets(res.data);
  };

  useEffect(() => {
    loadSweets();
  }, []);

  const handlePurchase = async (id) => {
    try {
      await purchaseSweet(id);
      alert("Sweet purchased!");
      loadSweets();
    } catch {
      alert("Purchase failed!");
    }
  };

  return (
    <div>
      <h2>Available Sweets</h2>
      {sweets.map((sweet) => (
        <SweetCard
          key={sweet.id}
          sweet={sweet}
          onPurchase={handlePurchase}
        />
      ))}
    </div>
  );
}
