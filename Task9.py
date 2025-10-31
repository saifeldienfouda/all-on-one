import random

def sequential_search(floors, target,):
    for floor in range(1, floors +1):
        if floor >= target:
            print(" egg will be broken at floor", floor)
            break

def binary_search(floors,target,):
    x = 1 
    n = floors
    while x <= n:
        mid = (x + n) // 2
        if mid >= target:
            print("egg will be broken at floor", mid)
            n = mid - 1
        break

floors = int(input("enter max floor in your flat"))
target = random.randint(1, floors)
while True:
    print("1. binary")
    print("2. sequential")
    print("3. exit")
    user_input = int(input("what do you want?"))
    if user_input == 1:
        result =binary_search(floors, target)
        print(result)
    elif user_input == 2:
        sequential_search(floors, target)
    elif user_input == 3:
        break
    else:
        print("i see your choise is not exist!!")

