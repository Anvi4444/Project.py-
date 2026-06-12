# Make a Expense Tracker :

expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category (Food/Travel/Study/Other): ")

        expenses.append({
            "name": name,
            "amount": amount,
            "category": category
        })

        print("Expense Added Successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses added yet!")
        else:
            print("\nAll Expenses:")
            for i, e in enumerate(expenses):
                print(i + 1, ":", e["name"], "-", e["amount"], "-", e["category"])

    elif choice == "3":
        total = 0
        for e in expenses:
            total += e["amount"]

        print("Total Expense:", total)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")