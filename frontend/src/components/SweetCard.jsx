import React from "react";

export default function SweetCard({ sweet, onPurchase }) {
  return (
    <div
      style={{
        border: "1px solid #ddd",
        borderRadius: 6,
        padding: 10,
        marginBottom: 10,
      }}
    >
      <h3>{sweet.name}</h3>
      <div>Category: {sweet.category}</div>
      <div>Price: ₹{sweet.price}</div>
      <div>Stock: {sweet.quantity}</div>
      <button
        onClick={() => onPurchase(sweet.id)}
        disabled={sweet.quantity <= 0}
      >
        {sweet.quantity <= 0 ? "Out of Stock" : "Purchase"}
      </button>
    </div>
  );
}
