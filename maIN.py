import csv
from datetime import datetime
import pandas as pd

data = "utilities_data.csv"
REPORT_FILE = "monthly_report.txt"
CHART_FILE = "monthly_utility_costs.png"
LABEL = ["timestamp", "date", "month", "utility", "consumption", "unit", "cost"]

print("=== Initial Utility Rates & Budgets Setup ===")
erate = float(input("Enter Electricity cost per kWh: "))
wrate = float(input("Enter Water cost per litres: "))
grate = float(input("Enter Gas cost per litres: "))
ebudget = float(input("Enter Monthly Budget of Electricity: "))
wbudget = float(input("Enter Monthly Budget of Water: "))
gbudget = float(input("Enter Monthly Budget of Gas: "))

COSTS = { "electricity": {"unit": "kWh", "rate": erate, "monthly_budget": ebudget}, "water": {"unit": "litres", "rate": wrate, "monthly_budget": wbudget}, "gas": {"unit": "litres", "rate": grate, "monthly_budget": gbudget},}

def input_data():
    now = datetime.now()
    da = now.strftime("%Y-%m-%d")
    mon = now.strftime("%Y-%m")
    tim = now.strftime("%H:%M:%S")

    print(f"\n--- Log Utility Consumption ({tim}) ---")
    rows_to_add = []

    for utility, info in COSTS.items():
        while True:
            try:
                use = float(input(f"Enter {utility} usage ({info['unit']}): ").strip())
                if use < 0:
                    print("Enter a positive value >= 0.")
                    continue
                break
            except ValueError:
                print("Enter a valid number value.")

        cost = round(use * info["rate"], 2)
        rows_to_add.append({
            "timestamp": tim,
            "date": da,
            "month": mon,
            "utility": utility,
            "consumption": use,
            "unit": info["unit"],
            "cost": cost,
        })

    with open(data, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=LABEL)
        if f.tell() == 0:
            writer.writeheader()
        writer.writerows(rows_to_add)

    print("Data logged successfully!")

def run_analysis():
    try:
        df = pd.read_csv(data)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        print("\nNo data available to analyze. Please add records first.")
        return

    if df.empty:
        print("\nNo data available to analyze. Please add records first.")
        return

    df["consumption"] = pd.to_numeric(df["consumption"], errors="coerce").fillna(0.0)
    df["cost"] = pd.to_numeric(df["cost"], errors="coerce").fillna(0.0)
    df["month"] = df["month"].astype(str)
    df["utility"] = df["utility"].astype(str).str.lower()

    available_months = sorted(df["month"].dropna().unique())
    print("\nAvailable months:", ", ".join(available_months))
    chosen = input(f"Enter month (YYYY-MM) or press Enter for '{available_months[-1]}': ").strip()
    month = chosen if chosen in available_months else available_months[-1]

    mdf = df[df["month"] == month]
    summary = mdf.groupby("utility", as_index=False).agg(
        total_consumption=("consumption", "sum"),
        total_cost=("cost", "sum"),)

    print("\n" + "=" * 48)
    print(f" MONTHLY ANALYSIS — {month}")
    print("=" * 48)
    for _, row in summary.iterrows():
        u = row["utility"]
        unit = COSTS.get(u, {}).get("unit", "")
        budget = COSTS.get(u, {}).get("monthly_budget", float("inf"))
        status = f"OVER BUDGET (>₹{budget:.2f})" if row["total_cost"] > budget else "OK"
        print(f" * {u.capitalize():11s}: {row['total_consumption']:7.2f} {unit:6s} | ₹{row['total_cost']:7.2f} | {status}")
    print("=" * 48)

def view_reports():
    try:
        df = pd.read_csv(data)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        print("\nNo consumption records found yet. Use option 1 to log readings.")
        return

    if df.empty:
        print("\nNo consumption records found yet. Use option 1 to log readings.")
        return

    df["consumption"] = pd.to_numeric(df["consumption"], errors="coerce").fillna(0.0)
    df["cost"] = pd.to_numeric(df["cost"], errors="coerce").fillna(0.0)
    df["month"] = df["month"].astype(str)
    df["utility"] = df["utility"].astype(str).str.lower()

    month = sorted(df["month"].dropna().unique())[-1]
    mdf = df[df["month"] == month]
    summary = mdf.groupby("utility", as_index=False).agg(
        total_consumption=("consumption", "sum"),
        total_cost=("cost", "sum"),
    )

    total_spend = mdf["cost"].sum()
    highest_row = summary.sort_values(by="total_cost", ascending=False).iloc[0]
    highest_utility = highest_row["utility"]
    alerts = []

    lines = [
        "=" * 48,
        f" SMART HOME UTILITY SUMMARY — {month}",
        "=" * 48,
        f"Total Entries Logged : {len(mdf)}",
        f"Total Monthly Cost   : ₹{total_spend:.2f}",
        f"Highest Cost Utility : {highest_utility.capitalize()} (₹{highest_row['total_cost']:.2f})",
        "-" * 48,
        "Breakdown by Utility:",
    ]

    for _, row in summary.iterrows():
        u = row["utility"]
        unit = COSTS.get(u, {}).get("unit", "")
        budget = COSTS.get(u, {}).get("monthly_budget", float("inf"))
        cost = row["total_cost"]
        cons = row["total_consumption"]

        status = "OK"
        if cost > budget:
            status = f"OVER BUDGET (>₹{budget:.2f})"
            alerts.append(f"{u.capitalize()} (₹{cost:.2f} vs budget ₹{budget:.2f})")

        lines.append(f" * {u.capitalize():11s}: {cons:7.2f} {unit:6s} | ₹{cost:7.2f} | Status: {status}")

    lines.append("-" * 48)
    lines.append("Budget Alerts:")
    if alerts:
        for alert in alerts:
            lines.append(f" [ALERT] {alert}")
    else:
        lines.append(" None — all utilities are within budget.")

    lines.append("-" * 48)
    lines.append("Efficiency Suggestions:")
    if highest_utility == "electricity":
        lines.append(" - Electricity is your highest-cost utility: shift heavy appliance/laundry cycles to off-peak hours and adjust AC/thermostat 1-2 degrees.")
    elif highest_utility == "water":
        lines.append(" - Water is your highest-cost utility: check for dripping faucets, shorten showers, and run washing machines only with full loads.")
    elif highest_utility == "gas":
        lines.append(" - Gas is your highest-cost utility: lower water heater temperature settings, use lids when boiling pots, and inspect seals.")

    if alerts:
        lines.append(" - One or more utilities exceeded their monthly budget threshold—review recent daily logs to spot sudden spikes.")

    lines.append("=" * 48)
    report = "\n".join(lines)

    print("\n" + report)
    with open(REPORT_FILE, mode="w", encoding="utf-8") as f:
        f.write(report + "\n")
    print(f"Report exported to '{REPORT_FILE}'.")

def main():
    while True:
        print("\n=== Smart Home Utility & Energy Consumption Monitor ===")
        print("1. Input Data")
        print("2. Run Analysis")
        print("3. View Reports")
        print("4. Exit")
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            input_data()
        elif choice == "2":
            run_analysis()
        elif choice == "3":
            view_reports()
        elif choice == "4":
            print("Exiting monitor. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")

if __name__ == "__main__":
    main()
