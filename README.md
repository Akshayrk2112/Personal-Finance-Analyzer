
# Personal Finance Analyzer 📊

A Python-based data analytics project that explores personal financial transactions, identifies spending patterns, analyzes cash flow, and generates professional financial dashboards using Python, Pandas, Matplotlib, and SQL.

## 📌 Project Overview

The Personal Finance Analyzer aims to transform raw transaction data into meaningful financial insights.

The project analyzes income, expenses, monthly cash flow, spending categories, recurring expenses, payment methods, and needs-versus-wants behavior.

It combines Python-based data analysis with SQL queries and visual dashboards to demonstrate an end-to-end data analytics workflow.

## 🎯 Project Objectives

- Explore and understand financial transaction data.
- Clean and preprocess raw transaction records.
- Analyze income and expenditure patterns.
- Calculate monthly cash flow and cash-flow surplus.
- Identify major spending categories and merchants.
- Compare needs versus wants.
- Analyze recurring and non-recurring expenses.
- Perform SQL-based analysis using SQLite.
- Build professional financial dashboards.
- Communicate findings through visualizations and reports.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and analysis |
| NumPy | Numerical operations |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| SQLite | Database management |
| SQL | Financial data querying |
| Git | Version control |
| GitHub | Project hosting |

## 📂 Project Structure

```text
Personal-Finance-Analyzer/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.py
│   ├── 02_data_cleaning.py
│   ├── 03_financial_analysis.py
│   ├── 04_load_sqlite.py
│   ├── 05_run_sql_queries.py
│   └── 06_advanced_analysis.py
│
├── src/
│   └── visualization.py
│
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
│
├── outputs/
│   ├── charts/
│   └── summaries/
│
├── reports/
│   └── day4_sql_findings.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 📊 Dataset Information

- Total transactions: 700
- Total columns: 16
- Dataset format: CSV
- Time period represented: January–December 2026
- Missing values: 0
- Duplicate transaction IDs: 0

**Dataset source:** [Personal Finance Spending Dashboard Dataset](https://github.com/DylanOrazi/Personal-Finance-Spending-Dashboard)

**Important:** The dataset contains synthetic/fictitious financial transactions. It does not represent actual bank accounts or real personal financial records.

## 🔍 Project Workflow

### 1. Data Exploration
- Examined dataset dimensions and data types.
- Checked missing values and duplicate records.
- Analyzed transaction types and categories.
- Identified potential outliers using the IQR method.

### 2. Data Cleaning
- Converted date columns into datetime format.
- Standardized text fields.
- Validated transaction IDs and amounts.
- Checked income/expense classifications.
- Exported the cleaned dataset.

### 3. Financial Analysis
- Calculated earned income and total deposits.
- Analyzed cash outflows.
- Identified category-wise expenditure.
- Calculated monthly cash flow.
- Identified top merchants.

### 4. SQL Analysis
- Imported cleaned data into SQLite.
- Created a transaction database.
- Executed SQL queries for financial analysis.
- Analyzed spending categories, recurring expenses, and payment methods.

### 5. Advanced Analysis
- Monthly cash-flow rate analysis.
- Needs versus wants comparison.
- Recurring expense analysis.
- Savings movement analysis.
- Identification of best and worst cash-flow months.

### 6. Data Visualization
Created two professional dashboards using Matplotlib:
- Financial Overview Dashboard
- Spending Behaviour Dashboard

## 📈 Key Findings

| Metric | Result |
|---|---:|
| Earned Income | 68,389.05 |
| Total Deposits | 69,397.69 |
| Cash Outflows | 62,312.81 |
| Cash-Flow Surplus | 7,084.88 |
| Cash-Flow Surplus Rate | 10.36% |
| Total Transactions | 700 |

### Additional Insights

- September recorded the highest monthly cash-flow surplus: 2,239.17.
- October recorded the lowest monthly cash flow: -746.38.
- Needs accounted for 66.13% of classified needs/wants spending.
- Wants accounted for 33.87%.
- Recurring expenses totaled 25,664.78.
- Housing was the largest expense category.

*Amounts are shown in dataset units because the dataset does not establish a verified currency.*

## 📊 Dashboards

### Financial Overview Dashboard

![Financial Overview](outputs/charts/financial_overview.png)

### Spending Behaviour Dashboard

![Spending Behaviour](outputs/charts/spending_behaviour.png)

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Akshayrk2112/Personal-Finance-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd Personal-Finance-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Download the dataset

Download `personal_finance_dataset.csv` from the dataset source linked above.

Place it inside:

```text
data/raw/personal_finance_dataset.csv
```

Create the `data/raw` and `data/processed` folders if they do not already exist.

### 7. Run the analysis scripts

Run the scripts from the project root in this order:

```bash
python notebooks/01_data_exploration.py
python notebooks/02_data_cleaning.py
python notebooks/03_financial_analysis.py
python notebooks/04_load_sqlite.py
python notebooks/05_run_sql_queries.py
python notebooks/06_advanced_analysis.py
```

Run the visualization script:

```bash
python src/visualization.py
```

The generated dashboards and analysis outputs will be saved in the `outputs/` directory.

## 📌 Analytical Assumptions

- Credit card payment transactions are excluded from cash outflows to avoid potentially double-counting purchases and repayments.
- Savings-category movements are analyzed separately because their direction and financial meaning are not sufficiently clear.
- Refunds are included in total deposits but excluded from earned income.
- Cash-flow surplus is calculated as total deposits minus adjusted cash outflows.
- Cash-flow surplus is not equivalent to net worth or verified savings.

## 🚀 Future Improvements

- Add interactive dashboard functionality.
- Include budget-versus-actual analysis.
- Add transaction-level filtering.
- Introduce automated monthly financial reports.
- Expand analysis with additional datasets.

## 👨‍💻 Author

**Akshay R K**

B.Tech Computer Science

[GitHub Profile](https://github.com/Akshayrk2112)

---

⭐ If you find this project useful, consider giving the repository a star!
