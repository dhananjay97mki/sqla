INSERT INTO customers(name,email,city)
VALUES
('Alice','alice@gmail.com','Nagpur'),
('Bob','bob@gmail.com','Pune'),
('Charlie','charlie@gmail.com','Mumbai');

INSERT INTO orders(customer_id,amount,order_date)
VALUES
(1,1500,'2026-07-01'),
(2,3200,'2026-07-10'),
(3,5000,'2026-07-15');