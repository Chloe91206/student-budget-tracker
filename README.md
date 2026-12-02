# Student Budget Tracker
CCT211 GUI Project 2 - Group 1

A Python desktop application for university students to record income and expenses, manage monthly budgets, and understand their spending habits.

## Team Contributions
- Chloe Wang: Developed records_window.py for viewing, adding, editing, deleting, and filtering transaction records.
- Elaine Li: Developed budget_window.py and category_window.py for monthly budgets, remaining budget calculations, over-budget warnings, and category management.
- Jenny Yu: Developed main.py, analysis_window.py, and generate_sample.py for the main menu, spending analysis, charts, and sample data.
- The team integrated the application windows and tested transaction management, monthly budgets, category management, and spending analysis.

## Features

### Transaction Records
- View income and expense records in a table.
- Choose a month and click Show to filter records by month.
- Add records with a date, amount, type, category, and spending nature.
- Double-click a record to edit it.
- Delete a selected record after confirmation.
- Use the Records menu, or Ctrl+N to add a record and Ctrl+D to delete the selected record.

Dates use the YYYY-MM-DD format. Transaction amounts must be greater than zero. A category must be chosen before saving.

### Monthly Budget
- Enter a month in YYYY-MM format.
- View, save, and change the monthly budget in CAD.
- View total monthly income and expenses.
- Calculate the remaining budget by subtracting expenses from the saved budget.
- Display the remaining budget in red when expenses exceed the monthly budget. Show a warning when saving a budget that is lower than total expenses.
- Click Save budget to save changes, or Show to reload the saved budget and monthly totals.

### Category Management
- Start with six categories: Food, Shopping, Transportation, Entertainment, Education, and Other.
- Add new categories.
- Select a category to rename or delete it.
- Check for empty or duplicate category names.
- Prevent users from renaming or deleting categories that are used by existing records.

### Spending Analysis
- Select a month and click Update to view the latest records.
- View total income, total expenses, and balance.
- View expense totals by category.
- Compare Necessary, Unplanned, and Impulse spending.
- Click View Spending Chart to see a horizontal chart of category expenses.

## Requirements
- Python 3
- Tkinter with ttk support

The Python files use Python's standard library.

## How to Run
1. Download and extract the project, or clone the repository.
2. Open a terminal in the project folder.
3. Run the application:

### Windows:

python main.py

### Mac:

python3 main.py

The application automatically creates data/records.json from data/sample.json if it does not exist.

## Data Files
| File | Purpose |
|---|---|
| data/records.json | Stores income and expense records |
| data/budget.json | Stores budgets using months as keys |
| data/categories.json | Stores category names |
| data/sample.json | Stores sample transactions |

Each transaction contains an id, date, type, amount, category, and nature.
The sample generator prepares 60 transactions from September to November 2026, including 10 income records and 50 expense records.

## Project Files
| File | Purpose |
|---|---|
| main.py | Main menu and transaction file initialization |
| records_window.py | Transaction table and add/edit forms |
| budget_window.py | Monthly budget management |
| category_window.py | Category management |
| analysis_window.py | Monthly summaries and spending chart |
| generate_sample.py | Sample transaction generator |

