CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS orders (
  id SERIAL PRIMARY KEY,
  user_id INT NOT NULL,
  item TEXT NOT NULL,
  amount NUMERIC(10,2) NOT NULL,
  FOREIGN KEY (user_id) REFERENCES users(id)
);

INSERT INTO users (name, email) VALUES
('Alice', 'usman@lbistech.com'),
('Bob', 'ahmad@lbistech.com')
ON CONFLICT DO NOTHING;

INSERT INTO orders (user_id, item, amount) VALUES
(1, 'USB-C Cable', 9.99),
(2, 'Mechanical Keyboard', 79.00)
ON CONFLICT DO NOTHING;
