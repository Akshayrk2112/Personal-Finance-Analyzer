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

# Convert date column
df["date"] = pd.to_datetime(df["date"])

print("Cleaned dataset loaded successfully!")
print(df.head())


print("\nTRANSACTION SUMMARY")

print("\nTransaction Type:")
print(df["transaction_type"].value_counts())

print("\nIncome or Expense:")
print(df["income_or_expense"].value_counts())




# ----------------------------------------
# CORRECTED FINANCIAL ANALYSIS
# ----------------------------------------

# Separate earned income and refunds
earned_income = df.loc[
    df["category"].isin(["Income", "Side Income"])
    & (df["transaction_type"] == "Deposit"),
    "amount"
].sum()

refunds = df.loc[
    df["category"] == "Refund",
    "amount"
].sum()

total_deposits = df.loc[
    df["transaction_type"] == "Deposit",
    "amount"
].sum()

# Exclude savings movements and credit card payments
cash_outflows = df[
    (df["income_or_expense"] == "Expense")
    & (df["category"] != "Savings")
    & (df["merchant"] != "Credit Card Payment")
]

total_cash_outflows = cash_outflows["amount"].sum()

# Separate loan repayments
loan_repayments = df.loc[
    df["merchant"] == "Loan Servicer",
    "amount"
].sum()

# Ordinary spending excluding all debt repayments
ordinary_spending = cash_outflows.loc[
    cash_outflows["category"] != "Debt Payment",
    "amount"
].sum()

# Cash-flow surplus
cash_flow_surplus = total_deposits - total_cash_outflows

cash_flow_rate = (
    cash_flow_surplus / earned_income * 100
    if earned_income > 0 else 0
)

print("\nCORRECTED FINANCIAL SUMMARY")
print("Earned Income:", round(earned_income, 2))
print("Refunds:", round(refunds, 2))
print("Total Deposits:", round(total_deposits, 2))
print("Cash Outflows:", round(total_cash_outflows, 2))
print("Ordinary Spending:", round(ordinary_spending, 2))
print("Loan Repayments:", round(loan_repayments, 2))
print("Cash Flow Surplus:", round(cash_flow_surplus, 2))
print("Cash Flow Surplus Rate:", round(cash_flow_rate, 2), "%")

# Category-wise outflows, excluding savings transfers
category_summary = (
    cash_outflows.groupby("category")["amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCORRECTED CATEGORY SUMMARY")
print(category_summary)

# Monthly cash-flow summary
monthly_summary = (
    df[df["transaction_type"] == "Deposit"]
    .groupby(df["date"].dt.to_period("M"))["amount"]
    .sum()
    .to_frame("Deposits")
)

monthly_outflows = (
    cash_outflows.groupby(
        cash_outflows["date"].dt.to_period("M")
    )["amount"].sum()
    .to_frame("Cash Outflows")
)

monthly_summary = monthly_summary.join(
    monthly_outflows, how="outer"
).fillna(0)

monthly_summary["Cash Flow"] = (
    monthly_summary["Deposits"]
    - monthly_summary["Cash Outflows"]
)

print("\nCORRECTED MONTHLY SUMMARY")
print(monthly_summary)
