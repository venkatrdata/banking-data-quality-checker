-- Total number of transactions
SELECT COUNT(*) AS total_transactions
FROM banking_transactions;

-- Transaction count and total amount by type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_amount
FROM banking_transactions
GROUP BY transaction_type
ORDER BY transaction_type;

-- Find the highest transaction
SELECT
    transaction_id,
    customer_id,
    amount,
    transaction_type
FROM banking_transactions
ORDER BY amount DESC
LIMIT 1;

-- Find customers with more than one transaction
SELECT
    customer_id,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_amount
FROM banking_transactions
GROUP BY customer_id
HAVING COUNT(*) > 1
ORDER BY transaction_count DESC;

-- Check for duplicate transaction IDs
SELECT
    transaction_id,
    COUNT(*) AS duplicate_count
FROM banking_transactions
GROUP BY transaction_id
HAVING COUNT(*) > 1;

-- Check for missing values
SELECT
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS missing_customer_ids,
    COUNT(*) FILTER (WHERE amount IS NULL) AS missing_amounts,
    COUNT(*) FILTER (WHERE transaction_type IS NULL) AS missing_types,
    COUNT(*) FILTER (WHERE transaction_date IS NULL) AS missing_dates
FROM banking_transactions;