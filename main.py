import tkinter as tk
from tkinter import ttk
from analysis_window import AnalysisWindow
from records_window import RecordsWindow
from budget_window import BudgetWindow
from category_window import CategoryWindow
import json

# Sample data for testing purposes
def initialize_records():
    """Create records.json if it doesn't exist."""
    try:
        with open("data/records.json", "r") as file:
            pass

    except FileNotFoundError:
        with open("data/sample.json", "r") as file:
            records = json.load(file)
        with open("data/records.json", "w") as file:
            json.dump(records, file, indent=4)

class MainApp(tk.Tk):
    """Main window for the Student Budget Tracker."""

    def __init__(self):
        super().__init__()
        self.title("Student Budget Tracker")
        self.geometry("500x500")
        initialize_records()
        self.create_widgets()

    def create_widgets(self):
        """Create the main menu."""

        # Application title
        title_label = ttk.Label(
            self, 
            text="Student Budget Tracker", 
            font=("Arial", 22, "bold"))
        title_label.pack(pady=20)

        # Description
        description_label = ttk.Label(
            self, 
            text="Manage your money and spending habits")
        description_label.pack(pady=10)

        # Main menu buttons
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=30)

        # Records button (a)
        records_button = ttk.Button(
            button_frame,
            text="Records",
            command=self.open_records,
            width=25)
        records_button.pack(pady=10)

        # Budget button (b)
        budget_button = ttk.Button(
            button_frame,
            text="Monthly Budget",
            command=self.open_budget,
            width=25)
        budget_button.pack(pady=10)

        # Category button (b)
        category_button = ttk.Button(
            button_frame,
            text="Categories",
            command=self.open_categories,
            width=25)
        category_button.pack(pady=10)

        # Analysis button
        analysis_button = ttk.Button(
            button_frame,
            text="Analysis",
            command=self.open_analysis,
            width=25)
        analysis_button.pack(pady=10)

        # Exit button
        exit_button = ttk.Button(
            self,
            text="Exit",
            command=self.destroy)
        exit_button.pack(pady=20)

    def open_analysis(self):
        """Open the analysis window."""
        analysis_window = AnalysisWindow(self)

    def open_records(self):
        """Open the records window."""
        RecordsWindow(self)

    def open_budget(self):
        """Open the budget window."""
        BudgetWindow(self)

    def open_categories(self):
        """Open the category window."""
        CategoryWindow(self)

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()