import csv
import os

FILE_NAME = "expenses.csv"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Description", "Amount"])

print("Personal Expense Tracker")
print("CSV file is ready!")

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    description = input("Enter description: ")
    amount = float(input("Enter amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("Expense added successfully!")

def view_expenses():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        print("\n----- All Expenses -----")

        for row in reader:
            print("Date:", row[0])
            print("Category:", row[1])
            print("Description:", row[2])
            print("Amount: Rs.", row[3])
            print("------------------------")

def filter_expenses():
    search_category = input("Enter category to filter: ").lower()

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        found = False

        print("\n----- Filtered Expenses -----")

        for row in reader:
            if row[1].lower() == search_category:
                print(row)
                found = True

        if not found:
            print("No expenses found in this category.")

def category_summary():
    summary = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            category = row[1]
            amount = float(row[3])

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

    print("\n----- Category Summary -----")

    for category, total in summary.items():
        print(category, ": Rs.", total)

while True:
    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Filter Expenses")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        filter_expenses()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        print("Thank you for using Personal Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")