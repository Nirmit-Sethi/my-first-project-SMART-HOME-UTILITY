# my-first-project-SMART-HOME-UTILITY
A Python-based Smart Home Utility &amp; Energy Consumption Tracker that calculates electricity, gas, and water bills, logs data to CSV, generates monthly budget reports, and provides energy-saving tips using Pandas and Datetime.
# ⚡ Smart Home Utility & Energy Consumption Monitor

A menu-driven Python CLI application built collaboratively to track household electricity, water, and gas consumption, monitor monthly budgets (₹), and export detailed efficiency reports.

## 🚀 Key Features

* **Initial Rate & Budget Setup:** Configure custom per-unit rates (`kWh` and `litres`) and monthly budget limits for Electricity, Water, and Gas.
* **Data Logging (`utilities_data.csv`):** Validates user inputs and appends timestamped consumption and cost records using `csv.DictWriter` and `datetime`.
* **Monthly Analysis (`YYYY-MM`):** Aggregates total usage and spending per utility using `pandas` and compares costs against monthly budgets (`OK` vs. `OVER BUDGET`).
* **Automated Report Generation (`monthly_report.txt`):** Identifies the highest-cost utility, triggers budget alerts, provides tailored energy-saving tips, and exports the summary to a `.txt` file.

## 📂 Project Structure

```text
├── mAiN.py               # Main CLI application script
├── utilities_data.csv    # Auto-generated CSV storing timestamped utility logs
└── monthly_report.txt    # Auto-generated text report with budget alerts & tips
```

## 🛠️ Tech Stack

* **Python 3.x** – CLI menu, input validation, and exception handling
* **Pandas** – Data cleaning, numeric coercion, and monthly `groupby` aggregations
* **CSV (`DictWriter`)** – Structured local data persistence
* **Datetime** – Automatic date (`YYYY-MM-DD`), month (`YYYY-MM`), and time (`HH:MM:SS`) stamping

## 💻 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```

2. **Install Pandas:**
   ```bash
   pip install pandas
   ```

3. **Run the application:**
   ```bash
   python mAiN.py
   ```

## 🖥️ Sample Output

```text
================================================
 SMART HOME UTILITY SUMMARY — 2026-12
================================================
Total Entries Logged : 3
Total Monthly Cost   : ₹1450.00
Highest Cost Utility : Electricity (₹900.00)
------------------------------------------------
Breakdown by Utility:
 * Electricity:  150.00 kWh    | ₹ 900.00 | Status: OK
 * Gas        :   10.00 litres | ₹ 350.00 | Status: OK
 * Water      :  200.00 litres | ₹ 200.00 | Status: OK
------------------------------------------------
Budget Alerts:
 None — all utilities are within budget.
------------------------------------------------
Efficiency Suggestions:
 - Electricity is your highest-cost utility: shift heavy appliance/laundry cycles to off-peak hours and adjust AC/thermostat 1-2 degrees.
================================================
Report exported to 'monthly_report.txt'.
```

## 👥 Contributors

* **[NIRMIT SETHI]** – [[GitHub Profile Link](https://github.com/Nirmit-Sethi)]
* **[KANISHK RUNIJA]** – [[GitHub Profile Link](https://github.com/KanishkRunija)]
* **[DAKSH JAIN]** – [[GitHub Profile Link](https://github.com/DakshJain)]
* **[DIVYANSHU SHEKHAR CHAUHAN]** – [[GitHub Profile Link](https://github.com/divyanshushekhar906-stack)]
