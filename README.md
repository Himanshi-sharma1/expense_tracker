<div align="center">

# 💸 Expense Tracker

### A beginner-friendly Python CLI application to track your daily expenses

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)]()
[![No Dependencies](https://img.shields.io/badge/Dependencies-None-orange?style=for-the-badge)]()

</div>

---

## 📌 About The Project

**Expense Tracker** is a simple yet powerful command-line application built entirely in **Python** — with **zero external libraries**. It helps you record, view, and analyze your daily spending directly from the terminal.

All your data is automatically saved to a `expenses.json` file, so your records are always there every time you open the app.

> **Perfect for:** Python beginners looking for a real-world mini project that teaches core programming concepts.

---

## ✨ Features

| Feature | Description |
|---|---|
| ➕ **Add Expense** | Record amount, category, date, and description |
| 📋 **View All Expenses** | Display all records in a neat, aligned table |
| 💰 **Total Calculation** | Instantly see the grand total of all spending |
| 🔍 **Filter by Category** | View & total expenses for a specific category |
| 💾 **Auto Save & Load** | Data persists between sessions using a JSON file |
| 🛡️ **Error Handling** | Invalid inputs are caught gracefully — no crashes |
| 🔄 **Menu Loop** | Keeps running until you choose to exit |

---

## 📁 Project Structure

```
expense-tracker/
│
├── expense_tracker.py     ← Main application (all logic)
├── expenses.json          ← Auto-created when you add your first expense
├── README.md              ← Project documentation (you are here)
└── .gitignore             ← Keeps generated files out of Git
```

---

## 🔧 Requirements

- ✅ **Python 3.7 or higher**
- ✅ **No third-party libraries** — uses only Python built-ins:
  - `json` — reading and writing data
  - `os` — checking if the data file exists
  - `datetime` — working with dates

To check your Python version:
```bash
python --version
```

---

## 🚀 Getting Started

### Step 1 — Clone the Repository

```bash
git clone https://github.com/Himanshi-sharma1/expense_tracker.git
cd expense_tracker
```

### Step 2 — Run the App

```bash
python expense_tracker.py
```

> On some systems you may need `python3` instead of `python`.

That's it! No installation, no setup, no virtual environment needed.

---

## 🖥️ Application Preview

```
========================================
         EXPENSE TRACKER
========================================
  1. Add Expense
  2. View All Expenses
  3. Calculate Total Expenses
  4. Filter Expenses by Category
  5. Exit
----------------------------------------
  Enter your choice (1-5):
```

---

## 📖 Full Walkthrough

### 1. Adding an Expense

```
--- Add New Expense ---
Enter amount (e.g. 250.50): 120

  Common categories: Food, Transport, Shopping, Bills, Health, Other
Enter category: Food
Enter date (YYYY-MM-DD) [press Enter for today: 2025-07-14]:
Enter description (optional): Lunch at work

  [+] Expense of Rs.120.00 added successfully!
```

### 2. Viewing All Expenses

```
--- All Expenses ---

  ID    Date         Category        Amount (Rs.)  Description
  -----------------------------------------------------------------
  1     2025-07-14   Food            Rs.   120.00  Lunch at work
  2     2025-07-14   Transport       Rs.    50.00  Metro card top-up
  3     2025-07-13   Bills           Rs.   800.00  Electricity bill
  -----------------------------------------------------------------
  Total Records: 3
```

### 3. Calculating Total

```
--- Total Expenses ---

  You have 3 expense(s) recorded.
  Grand Total: Rs.970.00
```

### 4. Filtering by Category

```
--- Filter by Category ---

  Available categories: Bills, Food, Transport
  Enter category to filter by: Food

  Results for category: 'Food'

  ID    Date         Category        Amount (Rs.)  Description
  -----------------------------------------------------------------
  1     2025-07-14   Food            Rs.   120.00  Lunch at work
  -----------------------------------------------------------------
  1 expense(s)   Category Total: Rs.120.00
```

### 5. Invalid Input Handling

```
Enter amount (e.g. 250.50): hello
  [x] Invalid amount. Please enter a number (e.g. 100 or 49.99).

Enter amount (e.g. 250.50): -50
  [x] Amount must be greater than zero. Try again.

  Enter your choice (1-5): 9
  [x] '9' is not a valid choice. Please enter a number from 1 to 5.
```

---

## 💾 Data Storage Format

Expenses are saved to `expenses.json` in this clean, human-readable format:

```json
[
    {
        "id": 1,
        "amount": 120.0,
        "category": "Food",
        "date": "2025-07-14",
        "description": "Lunch at work"
    },
    {
        "id": 2,
        "amount": 50.0,
        "category": "Transport",
        "date": "2025-07-14",
        "description": "Metro card top-up"
    }
]
```

> You can open `expenses.json` in any text editor to view or manually edit your data.

---

## 🧠 Concepts Used (Great for Learning!)

This project is a hands-on demonstration of the following Python concepts:

| Concept | Where It's Used |
|---|---|
| **Functions** | Each feature is its own clean, reusable function |
| **While Loop** | The main menu keeps running until user exits |
| **Lists & Dictionaries** | Expenses stored as a list of dicts |
| **File I/O** | Reading and writing JSON data to disk |
| **Error Handling** | `try/except` blocks for invalid inputs |
| **String Formatting** | f-strings for clean, aligned table output |
| **Conditional Logic** | `if/elif/else` for menu routing |
| **List Comprehension** | Used in the filter-by-category feature |

---

## 🛠️ How the Code is Organized

```
expense_tracker.py
│
├── load_expenses()          ← Load data from JSON file
├── save_expenses()          ← Save data to JSON file
│
├── add_expense()            ← Feature: Add a new expense
├── show_all_expenses()      ← Feature: View all expenses
├── calculate_total()        ← Feature: Sum all amounts
├── filter_by_category()     ← Feature: Filter by category
│
├── show_menu()              ← Prints the main menu
└── main()                   ← Entry point + main while loop
```

---

## 🚧 Possible Improvements (Challenge Yourself!)

- [ ] Delete or edit an existing expense
- [ ] Sort expenses by date or amount
- [ ] Monthly spending summary / report
- [ ] Export data to CSV format
- [ ] Set a monthly budget limit and get warnings
- [ ] Add a search feature by description keyword
- [ ] Color-coded terminal output using `colorama`

---

## 📄 License

This project is open source and free to use for learning purposes.

```
MIT License — feel free to use, modify, and share.
```

---

<div align="center">

**Built with Python 🐍 | No libraries | Just pure logic**

*A beginner project that teaches real-world programming concepts*

⭐ If you found this helpful, give it a star on GitHub!

</div>
