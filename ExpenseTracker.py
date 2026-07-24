def expense_tracker():
    from datetime import datetime
    expenses = []
    
    while True:
        print("====Expense Tracker====")
        print("1. Add Expense")
        print("3. View all Expense")
        print("2. Remove Expense")
        print("5. EXIT\n")
        choice = input("Enter a choice: ")
        print()

        if(choice == "1"):
            while True:
                date = input("Enter Date (DD-MM-YYYY): ")
                try:
                    datetime.strptime(date, "%d-%m-%Y")
                    break
                except ValueError:
                     print("Invalid date format! Use DD-MM-YYYY.")
            try:
                  amount = float(input("Enter Amount: ₹"))
            except ValueError:
                  print("Invalid amount! Please enter a number.\n")
                  continue
            name = input("Enter expense name: ")
            expense = {"amount":amount,"date":date,"name":name}
            expenses.append(expense)
            print("Expense added\n")
        
        elif(choice == "2"):
            if not expenses:
                print("No expense available\n")
            else:
                print("Your Expenses:")
                for index, expense in enumerate(expenses, 1):
                        print(f"{index} ₹{expense['amount']} - {expense['name']} - {expense['date']}\n")
        
        elif(choice == "3"):
             if not expenses:
                print("No expense to remove\n")
             else:
                for index, expense in enumerate(expenses, 1):
                    print(f"{index}. ₹{expense['amount']} - {expense['name']} - {expense['date']}")
                try:
                    search_index = int(input("Enter expense number to remove: ")) - 1
                    if 0 <= search_index < len(expenses):
                        rem_expense = expenses.pop(search_index)
                        print(f"expense '{rem_expense}' removed\n")
                    else:
                        print("Invalid task number\n")
                except ValueError:
                    print("Invalid input. Please enter a valid task number.\n")
        
        elif choice == "5":
            print("GOODBYE!")
            break
        else:
            print("Invalid choice")
expense_tracker()  