
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter


# Find the main project folder
BASE_DIR = Path(__file__).resolve().parents[1]

# Define file paths
DATA_PATH = BASE_DIR / "data" / "processed" / "personal_finance_cleaned.csv"
CHARTS_DIR = BASE_DIR / "outputs" / "charts"

# Create charts folder if it doesn't exist
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

# Convert date column into datetime format
df["date"] = pd.to_datetime(df["date"])

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)
print(df.head())


# -----------------------------------------
# STEP 4: FINANCIAL METRICS
# -----------------------------------------

# Calculate earned income
earned_income = df[
    (df["income_or_expense"] == "Income") &
    (df["category"].isin(["Income", "Side Income"]))
]["amount"].sum()

# Calculate total refunds
refunds = df[
    (df["income_or_expense"] == "Income") &
    (df["category"] == "Refund")
]["amount"].sum()

# Identify credit card payment transactions
credit_card_payments = df["merchant"] == "Credit Card Payment"

# Calculate cash outflows
cash_outflows = df[
    (df["income_or_expense"] == "Expense") &
    (df["category"] != "Savings") &
    (~credit_card_payments)
]["amount"].sum()

# Calculate total deposits
total_deposits = earned_income + refunds

# Calculate cash-flow surplus
cash_flow_surplus = total_deposits - cash_outflows

# Calculate cash-flow rate
cash_flow_rate = (cash_flow_surplus / earned_income) * 100

# Display financial metrics
print("\nFINANCIAL OVERVIEW")
print("-------------------------")
print(f"Earned Income: {earned_income:,.2f}")
print(f"Refunds: {refunds:,.2f}")
print(f"Total Deposits: {total_deposits:,.2f}")
print(f"Cash Outflows: {cash_outflows:,.2f}")
print(f"Cash Flow Surplus: {cash_flow_surplus:,.2f}")
print(f"Cash Flow Rate: {cash_flow_rate:.2f}%")



# -----------------------------------------
# STEP 6: MONTHLY FINANCIAL ANALYSIS
# -----------------------------------------

# Identify valid cash outflows
outflow_df = df[
    (df["income_or_expense"] == "Expense") &
    (df["category"] != "Savings") &
    (df["merchant"] != "Credit Card Payment")
].copy()

# Calculate monthly deposits
monthly_income = df[
    df["income_or_expense"] == "Income"
].groupby("month_number")["amount"].sum()

# Calculate monthly expenses
monthly_expenses = outflow_df.groupby(
    "month_number"
)["amount"].sum()

# Combine monthly results
monthly_summary = pd.DataFrame({
    "Income": monthly_income,
    "Expenses": monthly_expenses
}).fillna(0)

# Calculate monthly cash flow
monthly_summary["Cash Flow"] = (
    monthly_summary["Income"] - monthly_summary["Expenses"]
)

# Ensure all 12 months appear in order
monthly_summary = monthly_summary.reindex(
    range(1, 13), fill_value=0
)

# Month names
month_names = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

monthly_summary.index = month_names

print("\nMONTHLY FINANCIAL SUMMARY")
print(monthly_summary.round(2))






# =============================================
# PREMIUM FINANCIAL OVERVIEW DASHBOARD
# =============================================

# Dashboard theme
BG = "#0B1220"
PANEL = "#151F32"
WHITE = "#F8FAFC"
MUTED = "#94A3B8"
BLUE = "#60A5FA"
ORANGE = "#FB923C"
GREEN = "#34D399"
RED = "#FB7185"
GRID = "#334155"

# Monthly cash-flow rate
monthly_summary["Cash Flow Rate"] = (
    monthly_summary["Cash Flow"] /
    monthly_summary["Income"].replace(0, float("nan")) * 100
)

# Create figure
fig = plt.figure(figsize=(18, 11), facecolor=BG)

gs = fig.add_gridspec(
    3, 4,
    height_ratios=[0.85, 2.1, 1.6],
    hspace=0.48,
    wspace=0.3,
    left=0.06,
    right=0.96,
    top=0.86,
    bottom=0.08
)

# =============================================
# HEADER
# =============================================

fig.text(
    0.06, 0.95,
    "PERSONAL FINANCE ANALYZER",
    fontsize=23,
    fontweight="bold",
    color=WHITE
)

fig.text(
    0.06, 0.915,
    "FINANCIAL PERFORMANCE  |  ANNUAL OVERVIEW 2026",
    fontsize=10,
    color=MUTED
)

fig.text(
    0.96, 0.945,
    "FINANCE DASHBOARD",
    fontsize=10,
    color=BLUE,
    ha="right",
    fontweight="bold"
)

# =============================================
# KPI CARDS
# =============================================

kpis = [
    ("EARNED INCOME", earned_income, BLUE, "Income + Side Income"),
    ("CASH OUTFLOWS", cash_outflows, ORANGE, "Adjusted expense outflows"),
    ("CASH FLOW SURPLUS", cash_flow_surplus, GREEN, "Deposits minus outflows"),
    ("CASH FLOW RATE", cash_flow_rate, GREEN, "Surplus / earned income")
]

for i, (title, value, color, subtitle) in enumerate(kpis):

    ax = fig.add_subplot(gs[0, i])
    ax.set_facecolor(BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Rounded card
    card = FancyBboxPatch(
        (0.02, 0.04), 0.96, 0.92,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor=PANEL,
        edgecolor=GRID,
        linewidth=0.8
    )
    ax.add_patch(card)

    # Accent line
    ax.plot(
        [0.09, 0.09], [0.25, 0.78],
        color=color,
        linewidth=4,
        solid_capstyle="round"
    )

    display_value = (
        f"{value:,.2f}%"
        if title == "CASH FLOW RATE"
        else f"{value:,.2f}"
    )

    ax.text(
        0.17, 0.72, title,
        fontsize=9,
        fontweight="bold",
        color=MUTED
    )

    ax.text(
        0.17, 0.43, display_value,
        fontsize=19,
        fontweight="bold",
        color=color
    )

    ax.text(
        0.17, 0.19, subtitle,
        fontsize=8,
        color=MUTED
    )

# =============================================
# CHART 1: MONTHLY INCOME VS OUTFLOWS
# =============================================

ax1 = fig.add_subplot(gs[1, :2])
ax1.set_facecolor(PANEL)

x = range(12)
width = 0.36

ax1.bar(
    [i - width / 2 for i in x],
    monthly_summary["Income"],
    width,
    color=BLUE,
    label="Deposits",
    edgecolor="none"
)

ax1.bar(
    [i + width / 2 for i in x],
    monthly_summary["Expenses"],
    width,
    color=ORANGE,
    label="Cash Outflows",
    edgecolor="none"
)

ax1.set_title(
    "Monthly Income vs Expenses",
    color=WHITE,
    fontsize=14,
    fontweight="bold",
    loc="left",
    pad=18
)

ax1.set_xticks(list(x))
ax1.set_xticklabels(month_names, color=MUTED)

ax1.tick_params(axis="y", colors=MUTED)

ax1.yaxis.set_major_formatter(
    FuncFormatter(lambda value, position: f"{value:,.0f}")
)

ax1.grid(
    axis="y",
    color=GRID,
    linestyle="--",
    alpha=0.5
)

ax1.set_axisbelow(True)

ax1.legend(
    facecolor=PANEL,
    edgecolor=GRID,
    labelcolor=WHITE,
    fontsize=9
)

for spine in ax1.spines.values():
    spine.set_visible(False)

# =============================================
# CHART 2: MONTHLY CASH FLOW
# =============================================

ax2 = fig.add_subplot(gs[1, 2:])
ax2.set_facecolor(PANEL)

cash_values = monthly_summary["Cash Flow"].tolist()

cash_colors = [
    GREEN if value >= 0 else RED
    for value in cash_values
]

bars = ax2.bar(
    month_names,
    cash_values,
    color=cash_colors,
    width=0.65,
    edgecolor="none"
)

ax2.axhline(0, color=WHITE, linewidth=0.8, alpha=0.6)

ax2.set_title(
    "Monthly Cash Flow",
    color=WHITE,
    fontsize=14,
    fontweight="bold",
    loc="left",
    pad=18
)

ax2.tick_params(axis="x", colors=MUTED)
ax2.tick_params(axis="y", colors=MUTED)

ax2.yaxis.set_major_formatter(
    FuncFormatter(lambda value, position: f"{value:,.0f}")
)

ax2.grid(
    axis="y",
    color=GRID,
    linestyle="--",
    alpha=0.5
)

ax2.set_axisbelow(True)

for spine in ax2.spines.values():
    spine.set_visible(False)

# Highlight best and worst months
best_index = cash_values.index(max(cash_values))
worst_index = cash_values.index(min(cash_values))

ax2.annotate(
    "BEST",
    xy=(best_index, cash_values[best_index]),
    xytext=(0, 12),
    textcoords="offset points",
    ha="center",
    color=GREEN,
    fontsize=8,
    fontweight="bold"
)

ax2.annotate(
    "LOWEST",
    xy=(worst_index, cash_values[worst_index]),
    xytext=(0, -20),
    textcoords="offset points",
    ha="center",
    color=RED,
    fontsize=8,
    fontweight="bold"
)

# =============================================
# CHART 3: CASH FLOW TREND
# =============================================

ax3 = fig.add_subplot(gs[2, :])
ax3.set_facecolor(PANEL)

cash_series = monthly_summary["Cash Flow"]

ax3.plot(
    month_names,
    cash_series,
    color=BLUE,
    linewidth=2.8,
    marker="o",
    markersize=7,
    markerfacecolor=WHITE,
    markeredgecolor=BLUE,
    markeredgewidth=2
)

ax3.fill_between(
    month_names,
    cash_series,
    0,
    where=(cash_series >= 0),
    color=GREEN,
    alpha=0.16
)

ax3.fill_between(
    month_names,
    cash_series,
    0,
    where=(cash_series < 0),
    color=RED,
    alpha=0.18
)

ax3.axhline(
    0,
    color=WHITE,
    linewidth=0.8,
    alpha=0.6
)

ax3.set_title(
    "Cash Flow Performance Trend",
    color=WHITE,
    fontsize=14,
    fontweight="bold",
    loc="left",
    pad=18
)

ax3.set_ylabel(
    "Cash Flow",
    color=MUTED
)

ax3.tick_params(axis="x", colors=MUTED)
ax3.tick_params(axis="y", colors=MUTED)

ax3.yaxis.set_major_formatter(
    FuncFormatter(lambda value, position: f"{value:,.0f}")
)

ax3.grid(
    color=GRID,
    linestyle="--",
    alpha=0.4
)

ax3.set_axisbelow(True)

for spine in ax3.spines.values():
    spine.set_visible(False)

# =============================================
# FOOTER
# =============================================

fig.text(
    0.06, 0.025,
    "PERSONAL FINANCE ANALYZER  |  PYTHON + PANDAS + MATPLOTLIB",
    color=MUTED,
    fontsize=8
)

fig.text(
    0.96, 0.025,
    "Illustrative synthetic dataset",
    color=MUTED,
    fontsize=8,
    ha="right"
)

# =============================================
# SAVE DASHBOARD
# =============================================

output_path = CHARTS_DIR / "financial_overview.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight",
    facecolor=BG
)

print("\nPremium Financial Dashboard created!")
print("Saved at:", output_path)

plt.show()
plt.close(fig)




# =============================================
# DASHBOARD 2: SPENDING BEHAVIOUR
# =============================================

# Filter expense transactions
spending_df = df[
    (df["income_or_expense"] == "Expense") &
    (df["category"] != "Savings") &
    (df["merchant"] != "Credit Card Payment")
].copy()

# Category-wise spending
category_spending = (
    spending_df.groupby("category")["amount"]
    .sum()
    .sort_values(ascending=True)
)

# Needs vs Wants
needs_wants = (
    spending_df[
        spending_df["needs_wants_savings"].isin(["Needs", "Wants"])
    ]
    .groupby("needs_wants_savings")["amount"]
    .sum()
)

# Top 10 merchants
top_merchants = (
    spending_df.groupby("merchant")["amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values(ascending=True)
)

# Recurring expense analysis
recurring_analysis = (
    spending_df.groupby("recurring")["amount"]
    .sum()
)

# Payment method analysis
payment_analysis = (
    spending_df.groupby("payment_method")["amount"]
    .sum()
    .sort_values(ascending=True)
)

print("\nSPENDING BEHAVIOUR DATA PREPARED")
print("--------------------------------")
print("Category count:", len(category_spending))
print("Needs and Wants:", needs_wants.to_dict())
print("Top merchants:", len(top_merchants))
print("Recurring groups:", recurring_analysis.to_dict())
print("Payment methods:", len(payment_analysis))






# =============================================
# PREMIUM SPENDING BEHAVIOUR DASHBOARD
# =============================================

# Calculate additional metrics
total_spending = spending_df["amount"].sum()

needs_amount = needs_wants.get("Needs", 0)
wants_amount = needs_wants.get("Wants", 0)

needs_percentage = needs_amount / (needs_amount + wants_amount) * 100
wants_percentage = wants_amount / (needs_amount + wants_amount) * 100

recurring_amount = recurring_analysis.get("Yes", 0)
non_recurring_amount = recurring_analysis.get("No", 0)

# Create dashboard
fig = plt.figure(figsize=(20, 13), facecolor=BG)

gs = fig.add_gridspec(
    3, 4,
    height_ratios=[0.8, 2.2, 2],
    hspace=0.48,
    wspace=0.38,
    left=0.06,
    right=0.96,
    top=0.87,
    bottom=0.07
)

# =============================================
# HEADER
# =============================================

fig.text(
    0.06, 0.96,
    "SPENDING BEHAVIOUR ANALYTICS",
    fontsize=23,
    fontweight="bold",
    color=WHITE
)

fig.text(
    0.06, 0.925,
    "CATEGORY ANALYSIS  |  SPENDING PATTERNS  |  PAYMENT INSIGHTS",
    fontsize=10,
    color=MUTED
)

fig.text(
    0.96, 0.95,
    "ANNUAL OVERVIEW 2026",
    fontsize=10,
    color=BLUE,
    ha="right",
    fontweight="bold"
)

# =============================================
# KPI CARDS
# =============================================

kpis = [
    ("TOTAL SPENDING", total_spending, BLUE),
    ("NEEDS SPENDING", needs_amount, GREEN),
    ("WANTS SPENDING", wants_amount, ORANGE),
    ("RECURRING SPENDING", recurring_amount, RED)
]

for i, (title, value, color) in enumerate(kpis):

    ax = fig.add_subplot(gs[0, i])
    ax.set_facecolor(BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    card = FancyBboxPatch(
        (0.02, 0.04), 0.96, 0.92,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor=PANEL,
        edgecolor=GRID,
        linewidth=0.8
    )

    ax.add_patch(card)

    ax.plot(
        [0.09, 0.09], [0.25, 0.78],
        color=color,
        linewidth=4,
        solid_capstyle="round"
    )

    ax.text(
        0.17, 0.70, title,
        fontsize=9,
        fontweight="bold",
        color=MUTED
    )

    ax.text(
        0.17, 0.38, f"{value:,.2f}",
        fontsize=18,
        fontweight="bold",
        color=color
    )

# =============================================
# CHART 1: CATEGORY SPENDING
# =============================================

ax1 = fig.add_subplot(gs[1, :2])
ax1.set_facecolor(PANEL)

categories = category_spending.index
values = category_spending.values

bars = ax1.barh(
    categories,
    values,
    color=BLUE,
    height=0.65
)

ax1.set_title(
    "Spending by Category",
    color=WHITE,
    fontsize=14,
    fontweight="bold",
    loc="left",
    pad=16
)

ax1.tick_params(axis="x", colors=MUTED)
ax1.tick_params(axis="y", colors=WHITE, labelsize=9)

ax1.xaxis.set_major_formatter(
    FuncFormatter(lambda value, position: f"{value:,.0f}")
)

ax1.grid(
    axis="x",
    color=GRID,
    linestyle="--",
    alpha=0.5
)

ax1.set_axisbelow(True)

for bar, value in zip(bars, values):
    ax1.text(
        value + 150,
        bar.get_y() + bar.get_height() / 2,
        f"{value:,.0f}",
        va="center",
        color=WHITE,
        fontsize=8
    )

for spine in ax1.spines.values():
    spine.set_visible(False)

# =============================================
# CHART 2: NEEDS VS WANTS
# =============================================

ax2 = fig.add_subplot(gs[1, 2:])
ax2.set_facecolor(PANEL)

wedges, texts, autotexts = ax2.pie(
    [needs_amount, wants_amount],
    labels=["Needs", "Wants"],
    colors=[GREEN, ORANGE],
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.78,
    wedgeprops={
        "width": 0.38,
        "edgecolor": PANEL,
        "linewidth": 3
    },
    textprops={
        "color": WHITE,
        "fontsize": 11
    }
)

for text in autotexts:
    text.set_color(WHITE)
    text.set_fontweight("bold")
    text.set_fontsize(11)

ax2.text(
    0, 0,
    f"{needs_percentage:.1f}%\nNeeds",
    ha="center",
    va="center",
    color=WHITE,
    fontsize=14,
    fontweight="bold"
)

ax2.set_title(
    "Needs vs Wants",
    color=WHITE,
    fontsize=14,
    fontweight="bold",
    pad=16
)

# =============================================
# CHART 3: TOP 10 MERCHANTS
# =============================================

ax3 = fig.add_subplot(gs[2, :2])
ax3.set_facecolor(PANEL)

merchant_bars = ax3.barh(
    top_merchants.index,
    top_merchants.values,
    color=ORANGE,
    height=0.65
)

ax3.set_title(
    "Top 10 Spending Merchants",
    color=WHITE,
    fontsize=14,
    fontweight="bold",
    loc="left",
    pad=16
)

ax3.tick_params(axis="x", colors=MUTED)
ax3.tick_params(axis="y", colors=WHITE, labelsize=8)

ax3.xaxis.set_major_formatter(
    FuncFormatter(lambda value, position: f"{value:,.0f}")
)

ax3.grid(
    axis="x",
    color=GRID,
    linestyle="--",
    alpha=0.5
)

ax3.set_axisbelow(True)

for spine in ax3.spines.values():
    spine.set_visible(False)


# =============================================
# CHART 4: RECURRING VS NON-RECURRING
# =============================================

ax4 = fig.add_subplot(gs[2, 2:3])
ax4.set_facecolor(PANEL)

recurring_labels = ["Non-recurring", "Recurring"]

recurring_values = [
    non_recurring_amount,
    recurring_amount
]

recurring_colors = [BLUE, RED]

bars = ax4.barh(
    recurring_labels,
    recurring_values,
    color=recurring_colors,
    height=0.5
)

ax4.set_title(
    "Recurring Expenses",
    color=WHITE,
    fontsize=12,
    fontweight="bold",
    pad=16
)

ax4.tick_params(axis="x", colors=MUTED)
ax4.tick_params(axis="y", colors=WHITE, labelsize=9)

ax4.xaxis.set_major_formatter(
    FuncFormatter(lambda value, position: f"{value/1000:.0f}k")
)

ax4.grid(axis="x", color=GRID, linestyle="--", alpha=0.5)
ax4.set_axisbelow(True)

for bar, value in zip(bars, recurring_values):
    ax4.text(
        value + 300,
        bar.get_y() + bar.get_height() / 2,
        f"{value:,.0f}",
        va="center",
        color=WHITE,
        fontsize=8
    )

for spine in ax4.spines.values():
    spine.set_visible(False)


# =============================================
# CHART 5: PAYMENT METHOD ANALYSIS
# =============================================

ax5 = fig.add_subplot(gs[2, 3:4])
ax5.set_facecolor(PANEL)

payment_bars = ax5.barh(
    payment_analysis.index,
    payment_analysis.values,
    color=ORANGE,
    height=0.55
)

ax5.set_title(
    "Payment Methods",
    color=WHITE,
    fontsize=12,
    fontweight="bold",
    pad=16
)

ax5.tick_params(axis="x", colors=MUTED)
ax5.tick_params(axis="y", colors=WHITE, labelsize=9)

ax5.xaxis.set_major_formatter(
    FuncFormatter(lambda value, position: f"{value:,.0f}")
)

ax5.grid(axis="x", color=GRID, linestyle="--", alpha=0.5)
ax5.set_axisbelow(True)

for bar, value in zip(payment_bars, payment_analysis.values):
    ax5.text(
        value + 100,
        bar.get_y() + bar.get_height() / 2,
        f"{value:,.0f}",
        va="center",
        color=WHITE,
        fontsize=8
    )

for spine in ax5.spines.values():
    spine.set_visible(False)


# =============================================
# FOOTER
# =============================================

fig.text(
    0.06, 0.025,
    "PERSONAL FINANCE ANALYZER  |  PYTHON + PANDAS + MATPLOTLIB",
    color=MUTED,
    fontsize=8
)

fig.text(
    0.96, 0.025,
    "Illustrative synthetic dataset",
    color=MUTED,
    fontsize=8,
    ha="right"
)

# =============================================
# SAVE DASHBOARD
# =============================================

output_path = CHARTS_DIR / "spending_behaviour.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight",
    facecolor=BG
)

print("\nPremium Spending Behaviour Dashboard created!")
print("Saved at:", output_path)

plt.show()
plt.close(fig)
