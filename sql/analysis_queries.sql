SELECT COUNT(*) AS total_transactions
FROM transactions;
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount
FROM transactions
GROUP BY transaction_type
ORDER BY transaction_count DESC;

SELECT
    income_or_expense,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount
FROM transactions
GROUP BY income_or_expense;

SELECT
    category,
    ROUND(SUM(amount), 2) AS total_spending
FROM transactions
WHERE transaction_type = 'Withdrawal'
  AND category != 'Savings'
  AND merchant != 'Credit Card Payment'
GROUP BY category
ORDER BY total_spending DESC;


SELECT
    merchant,
    ROUND(SUM(amount), 2) AS total_spending
FROM transactions
WHERE transaction_type = 'Withdrawal'
  AND category != 'Savings'
  AND merchant != 'Credit Card Payment'
GROUP BY merchant
ORDER BY total_spending DESC
LIMIT 10;


SELECT
    substr(date, 1, 7) AS month,
    ROUND(SUM(
        CASE
            WHEN transaction_type = 'Deposit'
            THEN amount
            ELSE 0
        END
    ), 2) AS total_deposits,

    ROUND(SUM(
        CASE
            WHEN income_or_expense = 'Expense'
             AND category != 'Savings'
             AND merchant != 'Credit Card Payment'
            THEN amount
            ELSE 0
        END
    ), 2) AS cash_outflows,

    ROUND(
        SUM(
            CASE
                WHEN transaction_type = 'Deposit'
                THEN amount
                ELSE 0
            END
        ) -
        SUM(
            CASE
                WHEN income_or_expense = 'Expense'
                 AND category != 'Savings'
                 AND merchant != 'Credit Card Payment'
                THEN amount
                ELSE 0
            END
        ), 2
    ) AS cash_flow

FROM transactions
GROUP BY substr(date, 1, 7)
ORDER BY month;

SELECT
    needs_wants_savings,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount
FROM transactions
WHERE transaction_type = 'Withdrawal'
  AND category != 'Savings'
  AND merchant != 'Credit Card Payment'
GROUP BY needs_wants_savings
ORDER BY total_amount DESC;


SELECT
    recurring,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount
FROM transactions
WHERE income_or_expense = 'Expense'
  AND category != 'Savings'
  AND merchant != 'Credit Card Payment'
GROUP BY recurring;


SELECT
    payment_method,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount
FROM transactions
WHERE transaction_type = 'Withdrawal'
  AND category != 'Savings'
  AND merchant != 'Credit Card Payment'
GROUP BY payment_method
ORDER BY total_amount DESC;