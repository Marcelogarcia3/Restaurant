import React, { useState, useEffect } from 'react';

const KDS = () => {
  const [orders, setOrders] = useState([
    { id: 101, table_id: 5, status: 'PENDING', total: 25.49, items: [{name: 'Burger', qty: 2}, {name: 'Salad', qty: 1}] }
  ]);

  useEffect(() => {
    // Health check ping/pong integration is coming in next steps.
    const timer = setTimeout(() => {
      setOrders(prev => [...prev, {
        id: 102,
        table_id: 3,
        status: 'PENDING',
        total: 14.50,
        items: [{name: 'Pizza', qty: 1}]
      }]);
    }, 5000);

    return () => clearTimeout(timer);
  }, []);

  const markReady = (orderId) => {
    setOrders(prev => prev.map(o => o.id === orderId ? { ...o, status: 'READY' } : o));
  };

  return (
    <div className="p-6 bg-gray-900 min-h-screen text-white">
      <h1 className="text-3xl font-bold mb-6 text-yellow-400">Kitchen Display System (KDS)</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {orders.map(order => (
          <div key={order.id} className={`rounded-xl shadow-lg p-5 flex flex-col justify-between border-l-8 ${
            order.status === 'READY' ? 'border-green-500 bg-gray-800' : 'border-yellow-500 bg-gray-800'
          }`}>
            <div>
              <div className="flex justify-between items-center border-b border-gray-700 pb-3 mb-3">
                <h2 className="text-2xl font-bold">Order #{order.id}</h2>
                <span className="text-lg font-semibold bg-gray-700 px-3 py-1 rounded">Table {order.table_id}</span>
              </div>
              <ul className="space-y-2 mb-4 text-lg">
                {order.items.map((item, idx) => (
                  <li key={idx} className="flex justify-between">
                    <span>{item.qty}x {item.name}</span>
                  </li>
                ))}
              </ul>
            </div>

            <div className="mt-auto pt-4 flex justify-between items-center border-t border-gray-700">
               <span className={`px-3 py-1 rounded text-sm font-bold ${
                  order.status === 'READY' ? 'text-green-400' : 'text-yellow-400'
                }`}>
                  {order.status}
               </span>
               {order.status !== 'READY' && (
                 <button
                   onClick={() => markReady(order.id)}
                   className="bg-green-600 hover:bg-green-500 text-white font-bold py-2 px-6 rounded transition-colors"
                 >
                   Mark Ready
                 </button>
               )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default KDS;
