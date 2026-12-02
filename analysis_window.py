import tkinter as tk
import json
from tkinter import ttk

class AnalysisWindow(tk.Toplevel):
    """Window for displaying monthly spending analysis."""

    def __init__(self, parent):
        super().__init__(parent)

        self.title("Student Budget Tracker - Analysis")
        self.geometry("800x700")
        self.minsize(650, 650)

        self.records = self.load_records()
        self.create_widgets()

    def create_widgets(self):
        # Window title
        title_label = ttk.Label(
            self, 
            text="Monthly Spending Analysis", 
            font=("Arial", 20, "bold"))
        title_label.pack(pady=20)

        # Description
        description_label = ttk.Label(
            self, 
            text="View your income, expenses, and spending habits.")
        description_label.pack(pady=5)

        # Month selection
        month_frame = ttk.Frame(self)
        month_frame.pack(pady=20)

        month_label = ttk.Label(
            month_frame,
            text="Select Month:")
        month_label.pack(side="left", padx=10)

        self.month_var = tk.StringVar(value="2026-11")

        self.month_combo = ttk.Combobox(
            month_frame,
            textvariable=self.month_var,
            state="readonly",
            width=15)
        self.month_combo.pack(side="left")

        # Financial summary
        self.summary_label = ttk.Label(
            self,
            text="",
            font=("Arial", 12))
        self.summary_label.pack(pady=10)

        # Category spending analysis
        self.category_label = ttk.Label(
            self,
            text="",
            font=("Arial", 12))
        self.category_label.pack(pady=10)

        # Spending nature analysis
        self.nature_label = ttk.Label(
            self,
            text="",
            font=("Arial", 12))
        self.nature_label.pack(pady=10)

        # Update when the selected month changes
        update_button = ttk.Button(
            month_frame,
            text="Update",
            command=self.update_summary)
        update_button.pack(side="left", padx=10)
        
        # Open spending chart
        chart_button = ttk.Button(
            month_frame,
            text="View Spending Chart",
            command=self.show_chart)
        chart_button.pack(side="left", pady=10)

        # Display initial summary
        self.update_summary()

    def update_summary(self):
        """Update the monthly financial summary."""

        # Reload records to get the latest changes
        self.records = self.load_records()

        # Get available months from the records
        months = []

        for record in self.records:
            month = record["date"][:7]
            if month not in months:
                months.append(month)

        months.sort()
        self.month_combo.config(values=months)

        # Select an available month if needed
        if self.month_var.get() not in months:
            if len(months) > 0:
                self.month_var.set(months[-1])
            else:
                self.month_var.set("")

        income, expenses, balance = self.calculate_summary()

        summary_text = (
            f"Total Income: ${income:.2f}\n"
            f"Total Expenses: ${expenses:.2f}\n"
            f"Balance: ${balance:.2f}"
        )
        self.summary_label.config(text=summary_text)

        # Update category analysis
        categories = self.calculate_categories()

        category_text = "Spending by Category\n\n"

        for category in categories:
            amount = categories[category]
            category_text += f"{category}: ${amount:.2f}\n"

        self.category_label.config(text=category_text)

        # Update spending nature analysis
        natures = self.calculate_natures()

        nature_text = "Spending by Nature\n\n"

        for nature in natures:
            amount = natures[nature]
            nature_text += f"{nature}: ${amount:.2f}\n"

        self.nature_label.config(text=nature_text)

    def load_records(self):
        """Load transaction records from JSON."""

        try:
            with open("data/records.json", "r") as file:
                records = json.load(file)
                return records

        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def calculate_summary(self):
        """Calculate income, expenses, and balance."""

        selected_month = self.month_var.get()

        total_income = 0
        total_expenses = 0

        for record in self.records:

            if record["date"][:7] == selected_month:
                if record["type"] == "income":
                    total_income += record["amount"]
                elif record["type"] == "expense":
                    total_expenses += record["amount"]

        balance = total_income - total_expenses

        return total_income, total_expenses, balance

    def calculate_categories(self):
        """Calculate expenses for each category."""

        selected_month = self.month_var.get()

        # Defult categories
        categories = {
            "Food": 0,
            "Shopping": 0,
            "Transportation": 0,
            "Entertainment": 0,
            "Education": 0,
            "Other": 0
        }

        for record in self.records:
            if record["date"][:7] == selected_month:
                if record["type"] == "expense":
                    category = record["category"]

                    # Add a new category if needed
                    if category not in categories:
                        categories[category] = 0
                    
                    categories[category] += record["amount"]

        return categories

    def calculate_natures(self):
        """Calculate expenses by spending nature."""

        selected_month = self.month_var.get()

        natures = {
            "Necessary": 0,
            "Unplanned": 0,
            "Impulse": 0
        }

        for record in self.records:
            if record["date"][:7] == selected_month:
                if record["type"] == "expense":
                    nature = record["nature"]

                    if nature in natures:
                        natures[nature] += record["amount"]

        return natures

    def show_chart(self):
        """Display a chart of spending by category."""

        self.update_summary()
        categories = self.calculate_categories()

        # Create a new window
        chart_window = tk.Toplevel(self)
        chart_window.title("Spending Chart")
        chart_window.geometry("550x400")

        # Chart title
        title_label = ttk.Label(
            chart_window,
            text="Spending by Category",
            font=("Arial", 16, "bold"))

        title_label.pack(pady=20)

        # Find the largest spending amount
        max_amount = max(categories.values())

        # Create a bar for each category
        for category in categories:
            amount = categories[category]
            row_frame = ttk.Frame(chart_window)
            row_frame.pack(fill="x", padx=20, pady=5)

            category_label = ttk.Label(
                row_frame,
                text=category,
                width=16)
            category_label.pack(side="left")

            # Calculate bar length
            percentage = 0

            if max_amount > 0:
                percentage = amount / max_amount * 100

            bar = ttk.Progressbar(
                row_frame,
                maximum=100,
                value=percentage)
            bar.pack(side="left", fill="x", expand=True)

            amount_label = ttk.Label(
                row_frame,
                text=f"${amount:.2f}",
                width=10)
            amount_label.pack(side="left", padx=10)
    
# Run this file independently for testing
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    window = AnalysisWindow(root)
    window.protocol("WM_DELETE_WINDOW", root.destroy)

    root.mainloop()