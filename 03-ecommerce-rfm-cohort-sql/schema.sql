-- E-commerce analytics schema (SQLite; works in MySQL/PostgreSQL with minor date-function changes)
DROP TABLE IF EXISTS order_items; DROP TABLE IF EXISTS orders; DROP TABLE IF EXISTS products; DROP TABLE IF EXISTS customers;
CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, signup_date DATE, city TEXT, channel TEXT);
CREATE TABLE products  (product_id INTEGER PRIMARY KEY, product_name TEXT, category TEXT, price INTEGER);
CREATE TABLE orders    (order_id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(customer_id), order_date DATE, status TEXT);
CREATE TABLE order_items (order_id INTEGER REFERENCES orders(order_id), product_id INTEGER REFERENCES products(product_id), quantity INTEGER, unit_price INTEGER);
CREATE INDEX idx_orders_cust ON orders(customer_id); CREATE INDEX idx_items_order ON order_items(order_id);
