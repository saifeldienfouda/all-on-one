import random


numper = random.randint(1, 100)
attempts = 0

while True:

    choice = int(input( "enter a numper between 1,100 " ))
    attempts += 1
    if choice < numper :
        print("higher")
    elif choice > numper :
        print("lower")
    else: 
        print("you win ")
        print("You guessd it in ", attempts )
        break