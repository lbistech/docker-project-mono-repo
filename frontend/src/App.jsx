import { useEffect, useState } from "react";

function App() {
  const [users, setUsers] = useState([]);
  const [orders, setOrders] = useState([]);

  useEffect(() => {
    fetch("/api/users-proxy")
      .then(res => res.json())
      .then(setUsers)
      .catch(console.error);

    fetch("/api/orders-proxy")
      .then(res => res.json())
      .then(setOrders)
      .catch(console.error);
  }, []);

  return (
    <div style={{ fontFamily: "sans-serif", padding: 24 }}>
      <h1>Mini-Shop</h1>
      <h2>Users</h2>
      <pre>{JSON.stringify(users, null, 2)}</pre>

      <h2>Orders</h2>
      <pre>{JSON.stringify(orders, null, 2)}</pre>
    </div>
  );
}

export default App;
