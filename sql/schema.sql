
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id TEXT PRIMARY KEY,
    date TEXT,
    month TEXT,
    month_number INTEGER,
    year INTEGER,
    account_type TEXT,
    transaction_type TEXT,
    category TEXT,
    subcategory TEXT,
    merchant TEXT,
    payment_method TEXT,
    amount REAL,
    income_or_expense TEXT,
    needs_wants_savings TEXT,
    recurring TEXT,
    notes TEXT
);
