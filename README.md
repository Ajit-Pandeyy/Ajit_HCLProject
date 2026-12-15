# Personal Expense Tracker and Budget Dashboard (Project #9)

A beginner-friendly data analysis project built for the **Second-Year B.Tech HCL Data Analytics Training** submission. It demonstrates end-to-end data cleaning, statistical analysis, budget tracking, and multi-library visualization using Python.

> **Note:** This project uses a **synthetic dataset** (`expenses.csv`) generated programmatically with a fixed random seed (`RANDOM_SEED = 42`) so that all results are 100% reproducible.

---

## Technologies Used
- **Python 3**
- **Pandas** — Data loading, cleaning, grouping, and aggregation
- **NumPy** — Statistical calculations (mean, median, standard deviation)
- **Matplotlib** — Category pie chart and monthly budget comparison bar chart
- **Seaborn** — Styled category-wise expenditure bar chart
- **Plotly** — Interactive monthly expenditure trend HTML chart

---

## Project Structure
```text
.
├── expense_analysis.py          # Complete Python implementation
├── expenses.csv                 # Original synthetic dataset (150 records, 6 months)
├── requirements.txt             # Required Python libraries
├── README.md                    # Project overview and instructions
└── outputs/
    ├── cleaned_expenses.csv     # Cleaned dataset (duplicates removed, missing filled)
    ├── monthly_summary.csv      # Monthly expenditure and ₹15,000 budget status
    ├── category_pie.png         # Matplotlib category expenditure pie chart
    ├── category_bar.png         # Seaborn category expenditure bar chart
    ├── budget_comparison.png    # Matplotlib monthly expenditure vs. budget chart
    ├── monthly_trend.html       # Plotly interactive monthly trend chart
    └── insights.txt             # Five key insights derived from the analysis
```

---

## Methodology
1. **Synthetic Dataset Generation (`expenses.csv`)**:
   - Generates 150 realistic student/personal expense transactions spanning 6 months (Jan 2026 – Jun 2026) across 7 categories (`Food`, `Transport`, `Shopping`, `Education`, `Entertainment`, `Bills`, `Miscellaneous`).
   - Intentionally includes **duplicate records**, **missing categories**, and **refund transactions** (negative amounts) to demonstrate data cleaning.
2. **Data Cleaning**:
   - Removes exact duplicate rows (`drop_duplicates()`).
   - Fills missing `Category` values with `'Miscellaneous'`.
   - Parses `Date` into standard `datetime` objects and extracts `Month` labels.
   - Preserves negative refund amounts so that net expenditure reflects actual spending.
3. **Analysis & Budget Tracking**:
   - Computes gross expenditure, total refunds, and net expenditure.
   - Calculates transaction mean, median, and standard deviation using NumPy.
   - Aggregates expenditure by month and category, identifying the highest-spending category and month.
   - Compares each month against a **₹15,000 monthly budget** and flags over-budget months.
4. **Visualization & Insights**:
   - Generates four clean, labeled charts (Matplotlib, Seaborn, Plotly) and writes five data-driven insights to `outputs/insights.txt`.

---

## How to Run

### 1. Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the analysis script
```bash
python expense_analysis.py
```

All cleaned datasets, charts, and insights will be generated inside the `outputs/` directory.


## Supplementary deliverables
See sql/README.md for the Oracle schema, SQL*Loader control, analysis views, and PL/SQL budget procedure. See documentation/ for the ER diagram, verified CSV reconciliation and Power BI setup instructions. Oracle and Power BI Desktop were not executed in this environment.

## Interactive dashboard prototype
Open outputs/power_bi_dashboard.html in a browser (offline). It is a Plotly-based simulation, not a native Power BI .pbix. The corresponding static preview is outputs/power_bi_dashboard_preview.png. Run python generate_dashboard.py to regenerate both.
