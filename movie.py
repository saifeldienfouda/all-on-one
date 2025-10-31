movies = ["A Space Odyssey","The Lighthouse","Interstellar","Cast Away","Zodiac"]

while True:
    print("1. add")
    print("2. remove")
    print("3. search")
    print("4. show all movies")
    print("5. esc")
    choice = input("what do you want?")

    if choice == "1":
        name =input("movie name:")
        movies.append(name)
        print("added")

    elif choice == "2":
        name = input("movie name:")
        if name in movies:
            movies.remove(name)
            print("removed")
        else:
            print("not found")

    elif choice == "3":
        name = input("movie name:")
        if name in movies:
            print(name)
        else:
            print("not found")

    elif choice == "4":
        print(movies)

    elif choice == "5":
        break

    else:
        print("not found")

