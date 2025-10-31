def prime():
    while True:
        num = int(input("Number:??"))
        for i in range(2, num) :
            if num % i == 0 :
                print(" Not  prime! ")
            if num % i != 0 :
                print("Prime!!")
            break

def pronic(num):
    while True:
        x = int(num ** (1/2))
        if (x)*(x + 1) ==  num:
            print("pronic!!")
        if (x)*(x + 1) !=  num:
            print("Not pronic!")
        break

def show_menu():
    while True:
        print("1.Primeee!??")
        print("2.Proniccc!??")
        print("3.Exit")
        print(" To chek if the numper prime → 1")
        print(" To chek if the numper pronic → 2")
        print("3. To exit")

        choice = int(input("Choice opreation."))

        if choice == 1:
            result_1 = prime()
            prime(result_1)
        if choice == 2:
            num_1 = int(input("Numper..?"))
            pronic(num_1)
        if choice == 3:
            print(".....")
            break
        if choice != (1,2,3):
            print("Invalid choice")
show_menu()


