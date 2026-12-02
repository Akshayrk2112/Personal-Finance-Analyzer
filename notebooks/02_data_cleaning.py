import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Original dataset
input_path = BASE_DIR / "data" / "raw" / "personal_finance_dataset.csv"

# Load data
df = pd.read_csv(input_path)

print("Original dataset shape:", df.shape)

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

print("\nDuplicate transaction IDs:")
print(df["transaction_id"].duplicated().sum())

text_columns = [
    "account_type",
    "transaction_type",
    "category",
    "subcategory",
    "merchant",
    "payment_method",
    "income_or_expense",
    "needs_wants_savings",
    "recurring"
]

for column in text_columns:
    df[column] = df[column].str.strip()

print("\nInvalid amounts:")
print(df["amount"].isna().sum())

print("\nZero amounts:")
print((df["amount"] == 0).sum())

print("\nNegative amounts:")
print((df["amount"] < 0).sum())

expected_types = {
    "Deposit": "Income",
    "Withdrawal": "Expense",
    "Transfer": "Expense"
}

expected_classification = df["transaction_type"].map(expected_types)

mismatches = df[
    df["income_or_expense"] != expected_classification
]

print("\nClassification mismatches:")
print(len(mismatches))


# Save processed data
output_path = BASE_DIR / "data" / "processed" / "personal_finance_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaning completed!")
print("Final dataset shape:", df.shape)
print("Cleaned dataset saved successfully!")


