import React, { useState, useEffect } from 'react';

const Menu = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const mockData = [
          { id: 1, name: 'Burger', price: 10.99, stock_status: 'IN_STOCK' },
          { id: 2, name: 'Pizza', price: 14.50, stock_status: 'IN_STOCK' },
          { id: 3, name: 'Salad', price: 8.00, stock_status: 'OUT_OF_STOCK' },
        ];
        setProducts(mockData);
      } catch (error) {
        console.error('Failed to fetch products', error);
      } finally {
        setLoading(false);
      }
    };

    fetchProducts();
  }, []);

  if (loading) {
    return <div className="p-4">Loading Menu...</div>;
  }

  return (
    <div className="p-6 bg-gray-100 min-h-screen">
      <h1 className="text-3xl font-bold mb-6 text-gray-800">Menu</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {products.map(product => (
          <div key={product.id} className="bg-white rounded-xl shadow-md p-4 flex flex-col justify-between">
            <div>
              <h2 className="text-xl font-semibold text-gray-800">{product.name}</h2>
              <p className="text-gray-600 mt-2">${product.price.toFixed(2)}</p>
            </div>
            <div className="mt-4">
              <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                product.stock_status === 'IN_STOCK' ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'
              }`}>
                {product.stock_status === 'IN_STOCK' ? 'Available' : 'Out of Stock'}
              </span>
            </div>
            <button
              disabled={product.stock_status !== 'IN_STOCK'}
              className="mt-4 w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-bold py-2 px-4 rounded transition-colors"
            >
              Add to Order
            </button>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Menu;
