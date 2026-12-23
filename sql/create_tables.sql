CREATE TABLE IF NOT EXISTS banking_transactions (
    transaction_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    amount NUMERIC(12,2) NOT NULL,
    transaction_type VARCHAR(10) NOT NULL,
    transaction_date DATE NOT NULL
);