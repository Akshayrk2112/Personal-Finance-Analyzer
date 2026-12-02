# Day 4 – SQL and SQLite Analysis

## Objective
To store the cleaned personal finance dataset in an SQLite database and perform financial analysis using SQL queries.

## Database Implementation
- Database: SQLite
- Table: transactions
- Total records imported: 700
- Primary key: transaction_id

## SQL Operations Performed
1. Counted total transactions.
2. Analyzed transaction types.
3. Calculated income and expense totals.
4. Analyzed category-wise spending.
5. Identified the top 10 merchants.
6. Calculated monthly cash flow.
7. Compared needs and wants.
8. Analyzed recurring and non-recurring outflows.
9. Compared spending by payment method.

## Key Findings
- Total transactions: 700.
- Needs spending: 41,207.33.
- Wants spending: 21,105.48.
- Recurring outflows: 25,664.78.
- Non-recurring outflows: 36,648.03.
- Highest payment-method outflow: Bank Transfer, 29,491.59.

## Conclusion
The SQLite database was created successfully, and all 700 cleaned transactions were imported. Nine SQL queries were executed successfully to identify financial patterns and spending behaviour.

The results were compared with the Python analysis to validate consistency. Internal savings transfers and credit card payments were excluded from the relevant spending queries to reduce double counting.

*Note: The dataset is synthetic and the currency is unspecified. The findings are illustrative, not actual personal financial records.*