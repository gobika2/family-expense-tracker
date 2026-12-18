import csv
import os

expense = []

if os.path.exists("expenses.csv"):
    with open("expenses.csv", "r", newline="", encoding="utf-8") as file:
        for row in csv.reader(file):
            person = row[2] if len(row) > 2 else "Unknown"
            expense.append([row[0], float(row[1]), person])

while True:
    print("Family Expense Tracker")
    print("Welcome to our family")
    print("\n1. Add Expense")
    print("2. View Expense")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        expense_name = input("Enter expense: ")
        amount = float(input("Enter amount: "))
        person = input("Who spent? ")
        expense.append([expense_name, amount, person])
        with open("expenses.csv", "a", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow([expense_name, amount, person])
        print("Expense added successfully!")
        print("Expense name:", expense_name)
        print("Amount:", amount)

    elif choice == "2":
        if expense:
            print("Your Expenses:")
            for item in expense:
                print(item[0], "-", item[1], "-", item[2])
            total = sum(item[1] for item in expense)
            print("Total Amount:", total)
        else:
            print("No expenses found.")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.") 