
import pandas as pd
import numpy as np
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Load cleaned dataset
file_path = (
    BASE_DIR / "data" / "processed" /
    "personal_finance_cleaned.csv"
)

df = pd.read_csv(file_path)

df["date"] = pd.to_datetime(df["date"])

# Exclude savings movements and credit card payments
cash_outflows = df[
    (df["income_or_expense"] == "Expense")
    & (df["category"] != "Savings")
    & (df["merchant"] != "Credit Card Payment")
].copy()

print("Advanced analysis dataset loaded!")
print("Total transactions:", len(df))
print("Cash outflow transactions:", len(cash_outflows))



# -----------------------------------
# 1. MONTHLY FINANCIAL PERFORMANCE
# -----------------------------------

monthly_income = (
    df[df["transaction_type"] == "Deposit"]
    .groupby(df["date"].dt.month)["amount"]
    .sum()
)

monthly_expenses = (
    cash_outflows.groupby(
        cash_outflows["date"].dt.month
    )["amount"].sum()
)

monthly_analysis = pd.DataFrame({
    "Income": monthly_income,
    "Expenses": monthly_expenses
}).fillna(0)

monthly_analysis.index.name = "Month Number"

monthly_analysis["Net Cash Flow"] = (
    monthly_analysis["Income"]
    - monthly_analysis["Expenses"]
)

monthly_analysis["Cash Flow Rate (%)"] = np.where(
    monthly_analysis["Income"] > 0,
    monthly_analysis["Net Cash Flow"]
    / monthly_analysis["Income"] * 100,
    0
)

print("\nMONTHLY FINANCIAL PERFORMANCE")
print(monthly_analysis.round(2))

# Highest and lowest cash-flow months
best_month = monthly_analysis["Net Cash Flow"].idxmax()
worst_month = monthly_analysis["Net Cash Flow"].idxmin()

print("\nBest cash-flow month:", best_month)
print("Highest cash flow:",
      round(monthly_analysis.loc[best_month, "Net Cash Flow"], 2))

print("\nLowest cash-flow month:", worst_month)
print("Lowest cash flow:",
      round(monthly_analysis.loc[worst_month, "Net Cash Flow"], 2))




# -----------------------------------
# 2. NEEDS VS WANTS ANALYSIS
# -----------------------------------

needs_wants = cash_outflows[
    cash_outflows["needs_wants_savings"].isin(
        ["Needs", "Wants"]
    )
]

needs_wants_summary = (
    needs_wants.groupby("needs_wants_savings")["amount"]
    .sum()
)

total_needs_wants = needs_wants_summary.sum()

needs_wants_percentage = (
    needs_wants_summary / total_needs_wants * 100
)

print("\nNEEDS VS WANTS ANALYSIS")

print("\nTotal Amount:")
print(needs_wants_summary.round(2))

print("\nPercentage:")
print(needs_wants_percentage.round(2))





# -----------------------------------
# 3. RECURRING EXPENSE ANALYSIS
# -----------------------------------

recurring_summary = (
    cash_outflows.groupby("recurring")["amount"]
    .agg(["count", "sum", "mean"])
)

print("\nRECURRING EXPENSE ANALYSIS")
print(recurring_summary.round(2))

# Recurring expenses by category
recurring_categories = (
    cash_outflows[cash_outflows["recurring"] == "Yes"]
    .groupby("category")["amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP RECURRING EXPENSE CATEGORIES")
print(recurring_categories.round(2))




# -----------------------------------
# 4. TOP SPENDING CATEGORIES
# -----------------------------------

category_summary = (
    cash_outflows.groupby("category")["amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP SPENDING CATEGORIES")
print(category_summary.head(10).round(2))


# -----------------------------------
# 5. TOP MERCHANTS
# -----------------------------------

merchant_summary = (
    cash_outflows.groupby("merchant")["amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP 10 MERCHANTS")
print(merchant_summary.head(10).round(2))




# -----------------------------------
# 6. SAVINGS MOVEMENT ANALYSIS
# -----------------------------------

savings_movements = df[df["category"] == "Savings"]

savings_summary = (
    savings_movements.groupby("transaction_type")["amount"]
    .agg(["count", "sum"])
)

print("\nSAVINGS / INVESTMENT-LABELLED MOVEMENTS")
print(savings_summary.round(2))

print(
    "\nTotal amount in Savings category:",
    round(savings_movements["amount"].sum(), 2)
)




# -----------------------------------
# 7. SAVE ANALYSIS OUTPUTS
# -----------------------------------

output_dir = BASE_DIR / "outputs" / "summaries"
output_dir.mkdir(parents=True, exist_ok=True)

monthly_analysis.to_csv(
    output_dir / "monthly_financial_analysis.csv"
)

needs_wants_summary.to_csv(
    output_dir / "needs_vs_wants.csv"
)

recurring_summary.to_csv(
    output_dir / "recurring_expenses.csv"
)

category_summary.to_csv(
    output_dir / "category_analysis.csv"
)

merchant_summary.head(10).to_csv(
    output_dir / "top_merchants.csv"
)

savings_summary.to_csv(
    output_dir / "savings_movements.csv"
)

print("\nAll analysis summaries saved successfully!")




