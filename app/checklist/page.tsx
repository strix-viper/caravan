'use client';

import { useState } from 'react';

const ChecklistPage = () => {
  const [items, setItems] = useState([
    { id: 1, text: 'Check tire pressure', completed: false },
    { id: 2, text: 'Fill water tank', completed: false },
    { id: 3, text: 'Check battery level', completed: false },
    { id: 4, text: 'Pack food and supplies', completed: false },
  ]);

  const toggleItem = (id: number) => {
    setItems(
      items.map((item) =>
        item.id === id ? { ...item, completed: !item.completed } : item
      )
    );
  };

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-2xl font-bold mb-4">Caravan Checklist</h1>
      <ul>
        {items.map((item) => (
          <li
            key={item.id}
            onClick={() => toggleItem(item.id)}
            className={`cursor-pointer p-2 rounded-md ${
              item.completed ? 'line-through text-gray-500 bg-gray-100' : ''
            }`}
          >
            {item.text}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default ChecklistPage;
