
import random

while True:
    print("1. Make Password")
    print("2. Guess Game")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        length = int(input("Enter password length: "))

        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$"

        password = ""

        for i in range(length):
            password += random.choice(chars)

        print("Your password:", password)

    elif choice == "2":
        number = random.randint(1, 100)

        for i in range(7):
            guess = int(input("Guess a number (1-100): "))

            if guess == number:
                print("You won")
                break

            elif guess > number:
                print("higher")

            else:
                print("lower")

        else:
            print("You lost! the number was:", number)

    elif choice == "3":
        print("bye")
        break

    else:
        print("Invalid option!")
