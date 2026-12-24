-- Import transactions.csv into a table named transactions

-- 1. Overall fraud rate
SELECT COUNT(*) AS total_txns,
       SUM(is_fraud) AS fraud_txns,
       ROUND(100.0 * SUM(is_fraud) / COUNT(*), 2) AS fraud_rate_pct
FROM transactions;

-- 2. Fraud rate by merchant category
SELECT merchant_category,
       COUNT(*) AS total_txns,
       ROUND(100.0 * SUM(is_fraud) / COUNT(*), 2) AS fraud_rate_pct
FROM transactions
GROUP BY merchant_category
ORDER BY fraud_rate_pct DESC;

-- 3. Fraud rate by hour of day
SELECT hour,
       ROUND(100.0 * SUM(is_fraud) / COUNT(*), 2) AS fraud_rate_pct
FROM transactions
GROUP BY hour
ORDER BY hour;

-- 4. Customers with more than one fraud transaction
SELECT customer_id, COUNT(*) AS fraud_count
FROM transactions
WHERE is_fraud = 1
GROUP BY customer_id
HAVING COUNT(*) > 1
ORDER BY fraud_count DESC;
