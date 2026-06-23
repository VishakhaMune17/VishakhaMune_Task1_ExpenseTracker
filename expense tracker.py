# Expense Tracker

expensesList = []  # List of all expenses in form of dictionary

print("Welcome to Expense Tracker:")

while True:
    print("\n==== MENU ====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = int(input("Please enter your choice: "))

    # 1. Add Expense
    if choice == 1:
        date = input("Enter the date: ")
        category = input("Enter Category (food, travel): ")
        description = input("Please provide more details: ")
        amount = float(input("Enter the amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print("\nExpense added successfully!")

    # 2. View All Expenses
    elif choice == 2:
        if len(expensesList) == 0:
            print("No Expenses Added. Go spend some money first.")
        else:
            print("\n===== ALL EXPENSES =====")
            count = 1

            for eachExpense in expensesList:
                print(
                    f"Expense {count} -> "
                    f"Date: {eachExpense['date']}, "
                    f"Category: {eachExpense['category']}, "
                    f"Description: {eachExpense['description']}, "
                    f"Amount: {eachExpense['amount']}"
                )
                count += 1

    # 3. View Total Expense
    elif choice == 3:
        total = 0

        for eachExpense in expensesList:
            total += eachExpense["amount"]

        print("\nTOTAL EXPENSE =", total)

    # 4. Exit
    elif choice == 4:
        print("Thank you, you used our system.")
        break

    # Invalid Choice
    else:
        print("INVALID CHOICE. TRY AGAIN.")