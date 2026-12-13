inventory = {
    "Apple":  {"quantity": 50, "price": 2.0},
    "Banana": {"quantity": 30, "price": 1.5},
    "Orange": {"quantity": 10, "price": 3.0},
    "Mango":  {"quantity": 0,  "price": 5.0}
}

while True:
    print("\n1. Show inventory")
    print("2. Record a sale")
    print("3. Low stock report")
    print("4. Total inventory value")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("\nInventory:")
        for product, info in inventory.items():
            print(product, "| Quantity:", info["quantity"], "| Price:", info["price"])

    elif choice == "2":
        name = input("Enter product name: ")

        if name in inventory:
            amount = int(input("Enter quantity sold: "))

            if amount <= inventory[name]["quantity"]:
                inventory[name]["quantity"] = inventory[name]["quantity"] - amount
                print("Sale recorded.")
            else:
                print("Not enough stock.")
        else:
            print("Product not found.")

    elif choice == "3":
        print("\nLow or finished stock:")
        found = False
        for product, info in inventory.items():
            if info["quantity"] == 0:
                print(product, ": out of stock")
                found = True
            elif info["quantity"] < 15:
                print(product, ": low stock (", info["quantity"], "left )")
                found = True
        if not found:
            print("All products have sufficient stock.")

    elif choice == "4":
        total = 0
        for product, info in inventory.items():
            total = total + info["quantity"] * info["price"]
        print("Total inventory value:", total)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
