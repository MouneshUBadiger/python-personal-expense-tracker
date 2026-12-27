expenses = []
while True:
    print("=========================")
    print("Personal Expense Tracker")
    print("=========================")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

    choice = input("Enter your choice(1-4): ")
    print('You selected option: ', choice)

    if choice == "1":
        expense_name = input('Enter expense name: ')
        expense_name = expense_name.strip()
        if expense_name== "":
            print('Expense name cannot be empty!')
            continue
        try:
            amount = float(input('Enter amount: '))

        except ValueError:
            print('Please enter a valid number!')
            continue

        category = input('enter category: ')
        category = category.strip()
        if category=="":
            print('Category cannot be empty!')
            continue

        expense = [expense_name, amount, category]
        expenses.append(expense)
        print('Expense added successfully!')
        print(expenses)
    
        

    elif choice == "2":
        print('Your expenses : ')

        for expense in expenses:
            print("Expense:", expense[0])
            print("Amount:", expense[1])
            print("Category:", expense[2])
            print("----------------")

    elif choice == "3":
        total = 0
        for expense in expenses:
            total += expense[1]
        print('Total expenses: ', total)

    elif choice == "4":
        print("Thank you for using Personal Expense Tracker!")
        break

    else:
        print("Invalid choice! Please select between 1 and 4.")