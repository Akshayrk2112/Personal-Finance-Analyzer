import pandas as pd
df=pd.read_csv('C:/Users/aksha/Desktop/PRO1/data/raw/personal_finance_dataset.csv')

print(df.head())
print(df.shape)
print(df.shape[0])
print(df.shape[1])
print(df.columns)
df.info()
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate records:")
print(df.duplicated().sum())
print("\nStatistical summary:")
print(df.describe(include="all"))
# -----------------------------------
# ADDITIONAL DATA QUALITY CHECKS
# -----------------------------------

# 1. Check unique transaction IDs
print("\nUnique Transaction IDs:")
print(df["transaction_id"].nunique())

# 2. Check transaction types
print("\nTransaction Types:")
print(df["transaction_type"].value_counts())

# 3. Check categories
print("\nExpense Categories:")
print(df["category"].value_counts())

# 4. Check payment methods
print("\nPayment Methods:")
print(df["payment_method"].value_counts())

# 5. Check amount values
print("\nAmount Statistics:")
print(df["amount"].describe())

# 6. Check zero and negative amounts
print("\nZero Amount Transactions:")
print((df["amount"] == 0).sum())

print("\nNegative Amount Transactions:")
print((df["amount"] < 0).sum())

# 7. Check date range
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\nDate Range:")
print("Earliest:", df["date"].min())
print("Latest:", df["date"].max())

# 8. Check invalid dates
print("\nInvalid Dates:")
print(df["date"].isna().sum())

# 9. Check recurring transactions
print("\nRecurring Transactions:")
print(df["recurring"].value_counts())

# -----------------------------------
# TRANSACTION CLASSIFICATION CHECKS
# -----------------------------------

print("\nTransaction Type vs Income/Expense:")

print(pd.crosstab(
    df["transaction_type"],
    df["income_or_expense"]
))

print("\nCategory vs Transaction Type:")

print(pd.crosstab(
    df["category"],
    df["transaction_type"]
))

print("\nNeeds, Wants and Savings:")

print(df["needs_wants_savings"].value_counts())

print("\nAccount Types:")

print(df["account_type"].value_counts())
# -----------------------------------
# TRANSACTION CLASSIFICATION CHECKS
# -----------------------------------

print("\nTransaction Type vs Income/Expense:")

print(pd.crosstab(
    df["transaction_type"],
    df["income_or_expense"]
))

print("\nCategory vs Transaction Type:")

print(pd.crosstab(
    df["category"],
    df["transaction_type"]
))

print("\nNeeds, Wants and Savings:")

print(df["needs_wants_savings"].value_counts())

print("\nAccount Types:")

print(df["account_type"].value_counts())
# -----------------------------------
# DATE CONSISTENCY CHECK
# -----------------------------------

print("\nMonth Consistency:")

actual_month = df["date"].dt.month

print(
    "Incorrect month numbers:",
    (actual_month != df["month_number"]).sum()
)

print("\nYear Consistency:")

actual_year = df["date"].dt.year

print(
    "Incorrect years:",
    (actual_year != df["year"]).sum()
)
# -----------------------------------
# OUTLIER DETECTION USING IQR
# -----------------------------------

Q1 = df["amount"].quantile(0.25)

Q3 = df["amount"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR

upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["amount"] < lower_limit) |
    (df["amount"] > upper_limit)
]

print("\nOutlier Analysis:")

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

print("Number of potential outliers:", len(outliers))

print("\nPotential Outlier Transactions:")

print(
    outliers[
        ["transaction_id", "date", "category", "amount"]
    ]
)