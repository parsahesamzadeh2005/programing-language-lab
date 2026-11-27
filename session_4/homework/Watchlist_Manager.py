watchlist = []

while True:
    print("\n1. Add movie")
    print("2. Remove movie")
    print("3. Show watchlist")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter movie name: ")
        year = input("Enter year: ")
        rating = input("Enter rating: ")
        
        # Save as a Tuple
        movie = (name, year, rating)
        watchlist.append(movie)
        print("Movie added!")

    elif choice == "2":
        remove_name = input("Enter movie name to remove: ")
        
        found = False
        for movie in watchlist:
            if movie[0] == remove_name:
                watchlist.remove(movie)
                print("Movie removed!")
                found = True
                break
                
        if not found:
            print("Error 404")

    elif choice == "3":
        watchlist.sort()
        print("Your Watchlist:")
        for movie in watchlist:
            print("Name:", movie[0], "| Year:", movie[1], "| Rating:", movie[2])

    elif choice == "4":
        print("bye")
        break

    else:
        print("Invalid option")