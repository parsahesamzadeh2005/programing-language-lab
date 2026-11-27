balance = 1000000

while True:
    print("\n1. Show Balance")
    print("2. Withdraw")
    print("3. Deposit")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Your balance:", balance, "Toman")
        
    elif choice == "2":
        amount = int(input("Enter amount: "))
        if amount <= balance:
            balance = balance - amount
            print("Done! New balance:", balance, "Toman")
        else:
            print("Not enough money!")
            
    elif choice == "3":
        amount = int(input("Enter amount: "))
        balance = balance + amount
        print("Done! New balance:", balance, "Toman")
        
    elif choice == "4":
        print("bye")
        break
        
    else:
        print("Invalid option!")