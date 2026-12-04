

class Expense:

    def __init__(self, date, category, amount, description, expense_id=None):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.description = description
        self.expense_id = expense_id

    def to_dictionary(self):
        return {
            "date": self.date,
            "category": self.category,
            "amount": self.amount,
            "description": self.description
        }


def add_expense(expenses, expense):
    expenses.append(expense)


def filter_expenses(expenses, start_date="", end_date="", category=""):

    results = []

    for expense in expenses:

        date_matches = True
        category_matches = True

        if start_date and expense.date < start_date:
            date_matches = False

        if end_date and expense.date > end_date:
            date_matches = False

        if category and expense.category.lower() != category.lower():
            category_matches = False

        if date_matches and category_matches:
            results.append(expense)

    return results