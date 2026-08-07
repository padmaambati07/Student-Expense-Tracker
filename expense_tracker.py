import csv 
expenses = []

with open("expenses.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:

        if len(row) == 2:
            name, amount = row
            category = "Uncategorized"

        else:
            name, amount, category = row

        expenses.append({
            "name": name,
            "amount": float(amount),
            "category": category
        })

while True:
    print("\n--- Padma's Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total")
    print("4. View Category-wise Expenses")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ").capitalize()

        expenses.append({
            "name": name,
            "amount": amount,
            "category": category
        })

        print("Expense added successfully!")
        with open("expenses.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, amount,category])

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded.")

        else:
            print("\nYour Expenses:")

            for expense in expenses:
                print(f"{expense['name']} ({expense['category']}) - ₹{expense['amount']:.2f}")

    elif choice == "3":
        total = 0

        for expense in expenses:
            total += expense["amount"]

        print(f"Total spent: ₹{total:.2f}")

    elif choice == "4":
        category = input("Enter category: ")
        total = sum(expense["amount"] for expense in expenses if expense["category"] == category)
        print(f"Total spent on {category}: ₹{total:.2f}")

    elif choice == "5":
        print("Thank you for using the Expense Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")
