"""
Personal Expense Tracker and Budget Dashboard (Project #9)
Second-Year B.Tech HCL Data Analytics Training Submission

Note: This project uses a realistic SYNTHETIC dataset generated with a fixed
random seed for reproducibility and demonstration of data cleaning.
"""

import os
import random
from datetime import datetime, timedelta

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import seaborn as sns

# Fixed random seed for reproducible synthetic data
RANDOM_SEED = 42
MONTHLY_BUDGET = 15000.0
OUTPUT_DIR = "outputs"
RAW_DATA_FILE = "expenses.csv"


def generate_synthetic_dataset(filename=RAW_DATA_FILE, num_records=150):
    """
    Generate a realistic synthetic CSV dataset of 150 expense transactions
    spanning 6 months (Jan 2026 - Jun 2026), intentionally including:
    - Missing Category values
    - Duplicate records
    - Refund transactions (negative amounts)
    """
    random.seed(RANDOM_SEED)
    np.random.seed(RANDOM_SEED)

    categories = {
        "Food": [
            ("College Canteen Lunch", 60, 180),
            ("Grocery Store", 250, 950),
            ("Dinner with Friends", 300, 850),
            ("Tea & Snacks", 30, 120),
            ("Online Food Delivery", 180, 550),
        ],
        "Transport": [
            ("Metro Card Recharge", 200, 500),
            ("Auto Rickshaw Fare", 40, 180),
            ("Bus Pass", 300, 600),
            ("Cab Ride", 150, 450),
            ("Fuel Refill", 400, 1100),
        ],
        "Shopping": [
            ("Clothing Purchase", 600, 2200),
            ("Online Electronics Accessory", 350, 1500),
            ("Footwear", 700, 1800),
            ("Backpack / Bag", 500, 1400),
        ],
        "Education": [
            ("Textbooks & Reference Guides", 350, 1200),
            ("Notebook & Stationery", 80, 300),
            ("Online Course Fee", 500, 1800),
            ("Photocopy & Printing", 40, 150),
        ],
        "Entertainment": [
            ("Movie Ticket", 200, 500),
            ("OTT Subscription", 199, 649),
            ("Gaming / Bowling", 300, 900),
            ("Concert / College Fest Pass", 250, 800),
        ],
        "Bills": [
            ("Mobile Recharge", 239, 719),
            ("Wi-Fi Internet Bill", 599, 999),
            ("Electricity Share", 600, 1500),
            ("Hostel / PG Maintenance", 1200, 2500),
        ],
        "Miscellaneous": [
            ("Medical / Pharmacy", 100, 600),
            ("Haircut & Grooming", 150, 400),
            ("Gift for Friend", 250, 900),
            ("Laundry Service", 120, 350),
        ],
    }

    payment_methods = ["UPI", "Debit Card", "Cash", "Credit Card", "Net Banking"]
    category_weights = [0.28, 0.16, 0.14, 0.12, 0.10, 0.12, 0.08]
    category_names = list(categories.keys())

    # 6-month date range: 2026-01-01 to 2026-06-30
    start_date = datetime(2026, 1, 1)
    end_date = datetime(2026, 6, 30)
    total_days = (end_date - start_date).days

    # Generate 146 base records (4 duplicates will be added to reach 150 total)
    base_count = num_records - 4
    rows = []

    for i in range(1, base_count + 1):
        # Slightly bias some months to create realistic budget variations
        month_choice = random.choices(
            [1, 2, 3, 4, 5, 6], weights=[0.13, 0.12, 0.25, 0.13, 0.24, 0.13]
        )[0]
        if month_choice == 2:
            day = random.randint(1, 28)
        elif month_choice in [4, 6]:
            day = random.randint(1, 30)
        else:
            day = random.randint(1, 31)
        tx_date = datetime(2026, month_choice, day)

        # Keep within exact 6-month window
        if tx_date > end_date:
            tx_date = start_date + timedelta(days=random.randint(0, total_days))

        cat = random.choices(category_names, weights=category_weights)[0]
        desc, min_amt, max_amt = random.choice(categories[cat])
        amount = round(float(np.random.uniform(min_amt, max_amt)) * 1.15, 2)
        payment = random.choices(
            payment_methods, weights=[0.50, 0.20, 0.15, 0.10, 0.05]
        )[0]

        rows.append(
            {
                "Transaction_ID": f"TXN{i:04d}",
                "Date": tx_date.strftime("%Y-%m-%d"),
                "Category": cat,
                "Description": desc,
                "Amount": amount,
                "Payment_Method": payment,
            }
        )

    # Intentionally inject 5 refund transactions (negative amounts)
    refund_indices = [12, 38, 67, 99, 125]
    refund_details = [
        ("Shopping", "Refund: Returned Clothing Item", -650.00),
        ("Food", "Refund: Cancelled Food Order", -240.00),
        ("Transport", "Refund: Cancelled Cab Ride", -180.00),
        ("Education", "Refund: Returned Reference Book", -420.00),
        ("Entertainment", "Refund: Cancelled Movie Ticket", -310.00),
    ]
    for idx, (r_cat, r_desc, r_amt) in zip(refund_indices, refund_details):
        rows[idx]["Category"] = r_cat
        rows[idx]["Description"] = r_desc
        rows[idx]["Amount"] = r_amt

    # Intentionally inject 5 missing categories (NaN)
    missing_cat_indices = [8, 31, 58, 92, 134]
    for idx in missing_cat_indices:
        rows[idx]["Category"] = np.nan

    # Intentionally inject 4 duplicate records to bring total to 150
    duplicate_indices = [5, 27, 74, 110]
    for idx in duplicate_indices:
        rows.append(rows[idx].copy())

    df = pd.DataFrame(rows)
    df.to_csv(filename, index=False)
    print(f"[INFO] Synthetic dataset saved to '{filename}' ({len(df)} records).")
    return df


def load_and_clean_data(filename=RAW_DATA_FILE):
    """
    Load the raw CSV dataset, explore its structure, and clean:
    - Remove duplicate rows
    - Fill missing Category values with 'Miscellaneous'
    - Parse Date column and extract Month
    - Preserve negative Amount values as refunds so net expenditure is accurate
    """
    print("\n--- 1. DATA LOADING & EXPLORATION ---")
    df = pd.read_csv(filename)
    print(f"Raw dataset shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print("Columns and data types:\n", df.dtypes)
    print("\nMissing values per column (before cleaning):")
    print(df.isnull().sum())

    dup_count = df.duplicated().sum()
    refund_count = (df["Amount"] < 0).sum()
    print(f"\nDuplicate rows found: {dup_count}")
    print(f"Refund transactions found (negative amount): {refund_count}")

    print("\n--- 2. DATA CLEANING ---")
    # Remove exact duplicate records
    df_clean = df.drop_duplicates().copy()
    print(f"Removed {dup_count} duplicate rows. Remaining rows: {len(df_clean)}")

    # Handle missing Category values
    missing_cats = df_clean["Category"].isnull().sum()
    df_clean["Category"] = df_clean["Category"].fillna("Miscellaneous")
    print(f"Filled {missing_cats} missing Category values with 'Miscellaneous'.")

    # Format Date column and create Month columns for grouping
    df_clean["Date"] = pd.to_datetime(df_clean["Date"], format="%Y-%m-%d")
    df_clean["Month"] = df_clean["Date"].dt.to_period("M").astype(str)
    df_clean["Month_Label"] = df_clean["Date"].dt.strftime("%b %Y")
    df_clean = df_clean.sort_values("Date").reset_index(drop=True)

    # Save cleaned dataset
    cleaned_path = os.path.join(OUTPUT_DIR, "cleaned_expenses.csv")
    df_clean.to_csv(cleaned_path, index=False)
    print(f"Cleaned dataset saved to '{cleaned_path}'.")

    return df_clean, dup_count, missing_cats


def analyze_expenses(df_clean):
    """
    Perform expenditure analysis using Pandas and NumPy:
    - Total, gross, and refund amounts
    - Monthly expenditure and ₹15,000 budget comparison
    - Category-wise expenditure
    - NumPy mean, median, and standard deviation
    - Highest-spending category and month
    """
    print("\n--- 3. EXPENDITURE & BUDGET ANALYSIS ---")

    # Net expenditure accounts for refunds (negative amounts reduce total spend)
    net_total = df_clean["Amount"].sum()
    gross_spend = df_clean.loc[df_clean["Amount"] > 0, "Amount"].sum()
    total_refunds = abs(df_clean.loc[df_clean["Amount"] < 0, "Amount"].sum())

    print(f"Gross Expenditure (excluding refunds): ₹{gross_spend:,.2f}")
    print(f"Total Refunds Received:                ₹{total_refunds:,.2f}")
    print(f"Net Total Expenditure:                 ₹{net_total:,.2f}")

    # NumPy statistical metrics on all net transactions
    amounts_arr = df_clean["Amount"].to_numpy()
    tx_mean = np.mean(amounts_arr)
    tx_median = np.median(amounts_arr)
    tx_std = np.std(amounts_arr)

    print(f"\nTransaction Statistics (NumPy, including refunds):")
    print(f"  Mean:               ₹{tx_mean:,.2f}")
    print(f"  Median:             ₹{tx_median:,.2f}")
    print(f"  Standard Deviation: ₹{tx_std:,.2f}")

    # Monthly summary
    monthly_summary = (
        df_clean.groupby(["Month", "Month_Label"], as_index=False)["Amount"]
        .sum()
        .rename(columns={"Amount": "Total_Expenditure"})
        .sort_values("Month")
        .reset_index(drop=True)
    )
    monthly_summary["Total_Expenditure"] = monthly_summary["Total_Expenditure"].round(2)
    monthly_summary["Monthly_Budget"] = MONTHLY_BUDGET
    monthly_summary["Variance"] = (
        monthly_summary["Total_Expenditure"] - MONTHLY_BUDGET
    ).round(2)
    monthly_summary["Budget_Status"] = np.where(
        monthly_summary["Total_Expenditure"] > MONTHLY_BUDGET,
        "Over Budget",
        "Within Budget",
    )

    monthly_path = os.path.join(OUTPUT_DIR, "monthly_summary.csv")
    monthly_summary.to_csv(monthly_path, index=False)
    print(f"\nMonthly Summary (Budget = ₹{MONTHLY_BUDGET:,.0f}):")
    print(monthly_summary[["Month_Label", "Total_Expenditure", "Variance", "Budget_Status"]].to_string(index=False))

    # Category-wise summary
    category_summary = (
        df_clean.groupby("Category", as_index=False)["Amount"]
        .sum()
        .rename(columns={"Amount": "Total_Expenditure"})
        .sort_values("Total_Expenditure", ascending=False)
        .reset_index(drop=True)
    )
    category_summary["Total_Expenditure"] = category_summary["Total_Expenditure"].round(2)
    category_summary["Share_Pct"] = (
        category_summary["Total_Expenditure"] / net_total * 100
    ).round(2)

    print("\nCategory-wise Net Expenditure:")
    print(category_summary.to_string(index=False))

    top_category = category_summary.iloc[0]
    top_month = monthly_summary.loc[monthly_summary["Total_Expenditure"].idxmax()]
    over_budget_months = monthly_summary[
        monthly_summary["Budget_Status"] == "Over Budget"
    ]

    print(
        f"\nHighest-Spending Category: {top_category['Category']} "
        f"(₹{top_category['Total_Expenditure']:,.2f}, {top_category['Share_Pct']:.1f}%)"
    )
    print(
        f"Highest-Spending Month:    {top_month['Month_Label']} "
        f"(₹{top_month['Total_Expenditure']:,.2f})"
    )
    print(
        f"Months Exceeding Budget:   {len(over_budget_months)} of {len(monthly_summary)} "
        f"({', '.join(over_budget_months['Month_Label'].tolist()) if len(over_budget_months) > 0 else 'None'})"
    )

    stats = {
        "net_total": net_total,
        "gross_spend": gross_spend,
        "total_refunds": total_refunds,
        "tx_mean": tx_mean,
        "tx_median": tx_median,
        "tx_std": tx_std,
        "top_category": top_category,
        "top_month": top_month,
        "over_budget_months": over_budget_months,
        "total_clean_tx": len(df_clean),
    }
    return monthly_summary, category_summary, stats


def generate_visualizations(monthly_summary, category_summary):
    """
    Generate 4 charts:
    1. Matplotlib: Category-wise expenditure pie chart (outputs/category_pie.png)
    2. Matplotlib: Monthly expenditure vs budget comparison (outputs/budget_comparison.png)
    3. Seaborn: Category-wise expenditure bar chart (outputs/category_bar.png)
    4. Plotly: Interactive monthly expenditure trend (outputs/monthly_trend.html)
    """
    print("\n--- 4. GENERATING VISUALIZATIONS ---")

    # 1. Matplotlib: Category-wise expenditure pie chart
    plt.figure(figsize=(8, 6))
    colors = plt.cm.Set3(np.linspace(0, 1, len(category_summary)))
    wedges, texts, autotexts = plt.pie(
        category_summary["Total_Expenditure"],
        labels=category_summary["Category"],
        autopct="%1.1f%%",
        startangle=140,
        colors=colors,
        pctdistance=0.80,
    )
    for autotext in autotexts:
        autotext.set_fontsize(9)
        autotext.set_fontweight("bold")
    plt.title("Category-wise Net Expenditure Distribution", fontsize=14, fontweight="bold", pad=15)
    plt.legend(
        wedges,
        [
            f"{row['Category']} (₹{row['Total_Expenditure']:,.0f})"
            for _, row in category_summary.iterrows()
        ],
        title="Categories",
        loc="center left",
        bbox_to_anchor=(1, 0.5),
        fontsize=9,
    )
    plt.tight_layout()
    pie_path = os.path.join(OUTPUT_DIR, "category_pie.png")
    plt.savefig(pie_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {pie_path}")

    # 2. Matplotlib: Monthly expenditure vs budget comparison
    plt.figure(figsize=(9, 5))
    bar_colors = [
        "#e74c3c" if status == "Over Budget" else "#2ecc71"
        for status in monthly_summary["Budget_Status"]
    ]
    bars = plt.bar(
        monthly_summary["Month_Label"],
        monthly_summary["Total_Expenditure"],
        color=bar_colors,
        edgecolor="#333333",
        linewidth=0.7,
        width=0.55,
    )
    plt.axhline(
        y=MONTHLY_BUDGET,
        color="#2c3e50",
        linestyle="--",
        linewidth=2,
        label=f"Monthly Budget (₹{MONTHLY_BUDGET:,.0f})",
    )

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 300,
            f"₹{height:,.0f}",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )

    plt.title("Monthly Expenditure vs. ₹15,000 Budget", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Month", fontsize=11)
    plt.ylabel("Expenditure (₹)", fontsize=11)
    plt.ylim(0, max(monthly_summary["Total_Expenditure"].max(), MONTHLY_BUDGET) * 1.18)
    plt.grid(axis="y", linestyle=":", alpha=0.6)

    # Custom legend combining budget line and bar colors
    from matplotlib.patches import Patch

    legend_handles = [
        plt.Line2D([0], [0], color="#2c3e50", lw=2, linestyle="--", label=f"Budget (₹{MONTHLY_BUDGET:,.0f})"),
        Patch(facecolor="#2ecc71", edgecolor="#333333", label="Within Budget"),
        Patch(facecolor="#e74c3c", edgecolor="#333333", label="Over Budget"),
    ]
    plt.legend(handles=legend_handles, loc="upper right", fontsize=9)
    plt.tight_layout()
    budget_path = os.path.join(OUTPUT_DIR, "budget_comparison.png")
    plt.savefig(budget_path, dpi=150)
    plt.close()
    print(f"Saved: {budget_path}")

    # 3. Seaborn: Category-wise expenditure bar chart
    sns.set_theme(style="whitegrid")
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]
    plt.figure(figsize=(9, 5))
    ax = sns.barplot(
        data=category_summary,
        x="Category",
        y="Total_Expenditure",
        hue="Category",
        palette="viridis",
        legend=False,
    )
    for container in ax.containers:
        ax.bar_label(container, fmt="₹%.0f", padding=3, fontsize=9, fontweight="bold")
    plt.title("Category-wise Net Expenditure (Seaborn)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Expense Category", fontsize=11)
    plt.ylabel("Total Expenditure (₹)", fontsize=11)
    plt.xticks(rotation=20)
    plt.ylim(0, category_summary["Total_Expenditure"].max() * 1.15)
    plt.tight_layout()
    bar_path = os.path.join(OUTPUT_DIR, "category_bar.png")
    plt.savefig(bar_path, dpi=150)
    plt.close()
    print(f"Saved: {bar_path}")

    # 4. Plotly: Interactive monthly expenditure trend
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=monthly_summary["Month_Label"],
            y=monthly_summary["Total_Expenditure"],
            mode="lines+markers+text",
            name="Monthly Expenditure",
            text=[f"₹{val:,.0f}" for val in monthly_summary["Total_Expenditure"]],
            textposition="top center",
            line=dict(color="#1f77b4", width=3),
            marker=dict(size=10, color="#1f77b4"),
            hovertemplate="<b>%{x}</b><br>Expenditure: ₹%{y:,.2f}<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=monthly_summary["Month_Label"],
            y=[MONTHLY_BUDGET] * len(monthly_summary),
            mode="lines",
            name=f"Monthly Budget (₹{MONTHLY_BUDGET:,.0f})",
            line=dict(color="#e74c3c", width=2, dash="dash"),
            hovertemplate="Budget: ₹%{y:,.2f}<extra></extra>",
        )
    )
    fig.update_layout(
        title="Interactive Monthly Expenditure Trend (6 Months)",
        xaxis_title="Month",
        yaxis_title="Expenditure (₹)",
        template="plotly_white",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    trend_path = os.path.join(OUTPUT_DIR, "monthly_trend.html")
    fig.write_html(trend_path)
    print(f"Saved: {trend_path}")


def write_insights(monthly_summary, category_summary, stats, dup_count, missing_cats):
    """Write 5 meaningful insights derived from the actual analysis results."""
    over_months = stats["over_budget_months"]
    over_list = (
        ", ".join(
            f"{row['Month_Label']} (₹{row['Total_Expenditure']:,.2f}, +₹{row['Variance']:,.2f})"
            for _, row in over_months.iterrows()
        )
        if len(over_months) > 0
        else "None"
    )
    top_cat = stats["top_category"]
    second_cat = category_summary.iloc[1]
    top_month = stats["top_month"]
    lowest_month = monthly_summary.loc[monthly_summary["Total_Expenditure"].idxmin()]
    avg_monthly = monthly_summary["Total_Expenditure"].mean()

    insights = [
        "Personal Expense Tracker & Budget Dashboard — Key Insights (Synthetic Dataset)",
        "=" * 76,
        "",
        f"1. Overall Spending & Refund Impact: Across {stats['total_clean_tx']} cleaned transactions "
        f"(after removing {dup_count} duplicates and imputing {missing_cats} missing categories), "
        f"gross expenditure was ₹{stats['gross_spend']:,.2f}. Accounting for ₹{stats['total_refunds']:,.2f} "
        f"in refunds reduced the net 6-month expenditure to ₹{stats['net_total']:,.2f} "
        f"(average ₹{avg_monthly:,.2f}/month).",
        "",
        f"2. Dominant Expense Categories: '{top_cat['Category']}' was the highest-spending category at "
        f"₹{top_cat['Total_Expenditure']:,.2f} ({top_cat['Share_Pct']:.1f}% of net spend), followed by "
        f"'{second_cat['Category']}' at ₹{second_cat['Total_Expenditure']:,.2f} "
        f"({second_cat['Share_Pct']:.1f}%). Together, these two categories account for "
        f"{top_cat['Share_Pct'] + second_cat['Share_Pct']:.1f}% of total spending.",
        "",
        f"3. Budget Adherence (₹{MONTHLY_BUDGET:,.0f}/month): {len(over_months)} out of "
        f"{len(monthly_summary)} months exceeded the ₹{MONTHLY_BUDGET:,.0f} monthly budget: {over_list}.",
        "",
        f"4. Peak vs. Lowest Spending Month: Spending peaked in {top_month['Month_Label']} at "
        f"₹{top_month['Total_Expenditure']:,.2f}, while {lowest_month['Month_Label']} had the lowest "
        f"expenditure at ₹{lowest_month['Total_Expenditure']:,.2f} — a difference of "
        f"₹{top_month['Total_Expenditure'] - lowest_month['Total_Expenditure']:,.2f}.",
        "",
        f"5. Transaction Distribution (NumPy): Individual net transaction amounts have a mean of "
        f"₹{stats['tx_mean']:,.2f}, a median of ₹{stats['tx_median']:,.2f}, and a standard deviation of "
        f"₹{stats['tx_std']:,.2f}. The mean being higher than the median indicates a right-skewed "
        f"distribution driven by occasional high-value purchases (e.g., bills, shopping, or courses).",
    ]

    insights_path = os.path.join(OUTPUT_DIR, "insights.txt")
    with open(insights_path, "w", encoding="utf-8") as f:
        f.write("\n".join(insights) + "\n")
    print(f"\nSaved: {insights_path}")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    generate_synthetic_dataset(RAW_DATA_FILE, num_records=150)
    df_clean, dup_count, missing_cats = load_and_clean_data(RAW_DATA_FILE)
    monthly_summary, category_summary, stats = analyze_expenses(df_clean)
    generate_visualizations(monthly_summary, category_summary)
    write_insights(monthly_summary, category_summary, stats, dup_count, missing_cats)
    print("\n[SUCCESS] Expense analysis and dashboard generation complete!")


if __name__ == "__main__":
    main()
