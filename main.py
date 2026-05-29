class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.income = 0

    def add_expense(self, amount, category):
        self.expenses.append({"amount": amount, "category": category})

    def add_income(self, amount):
        self.income += amount

    def get_total_expenses(self):
        return sum(expense["amount"] for expense in self.expenses)

    def get_expenses_by_category(self, category):
        return [expense for expense in self.expenses if expense["category"] == category]

    def save_to_database(self, filename):
        with open(filename, "w") as file:
            file.write("Expenses:\n")
            for expense in self.expenses:
                file.write(f"{expense['amount']}, {expense['category']}\n")
            file.write(f"Income: {self.income}\n")

    def load_from_database(self, filename):
        try:
            with open(filename, "r") as file:
                lines = file.readlines()
                self.expenses = []
                self.income = 0
                for line in lines:
                    if line.startswith("Expenses:"):
                        continue
                    elif line.startswith("Income:"):
                        self.income = float(line.split(":")[1].strip())
                    else:
                        amount, category = line.strip().split(", ")
                        self.expenses.append({"amount": float(amount), "category": category})
        except FileNotFoundError:
            pass

def main():
    tracker = ExpenseTracker()
    while True:
        print("1. Add expense")
        print("2. Add income")
        print("3. Get total expenses")
        print("4. Get expenses by category")
        print("5. Save to database")
        print("6. Load from database")
        print("7. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            tracker.add_expense(amount, category)
        elif choice == "2":
            amount = float(input("Enter amount: "))
            tracker.add_income(amount)
        elif choice == "3":
            print(tracker.get_total_expenses())
        elif choice == "4":
            category = input("Enter category: ")
            print(tracker.get_expenses_by_category(category))
        elif choice == "5":
            filename = input("Enter filename: ")
            tracker.save_to_database(filename)
        elif choice == "6":
            filename = input("Enter filename: ")
            tracker.load_from_database(filename)
        elif choice == "7":
            break
        else:
            print("Invalid choice. Please choose again.")

if __name__ == "__main__":
    main()