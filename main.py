expenses = []
while True:
    print("=========================")
    print("Personal Expense Tracker")
    print("=========================")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")
    print("5. Search Expense")

    choice = input("Enter your choice(1-5): ")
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

    elif choice == "5":
         print("1. Search by name")
         print("2. Search by amount")
         print("3. Search by category")
         search_choice = input("Enter your choice: ")

         if search_choice == "1":
            search_name = input("Enter expense name: ")

            found = False
            for expense in expenses:
                if expense[0] == search_name:
                    print("Expense found!")
                    print("Expense:", expense[0])
                    print("Amount:", expense[1])
                    print("Category:", expense[2])
                    found = True
            
            if found == False:
                print("Expense not found!")

         elif search_choice == "2":
             search_amount = float(input("Enter amount to search: "))
             found = False
             for expense in expenses:
                 if expense[1] == search_amount:
                     print("Expense found!")
                     print("Expense:", expense[0])
                     print("Amount:", expense[1])
                     print("Category:", expense[2])
                     found = True
            
             if found == False:
                print("Expense not found!")

         elif search_choice == "3":
             search_category = input('Enter category to search:')
             found = False
             for expense in expenses:
                 if expense[2] == search_category:
                     print("Expense found!")
                     print("Expense:", expense[0])
                     print("Amount:", expense[1])
                     print("Category:", expense[2])
                     found = True

             if found == False:
                print("Expense not found!")
            
         
        
        



    else:
        print("Invalid choice! Please select between 1 and 4.")

  

