import json
from time import sleep
import random


file =  open("bank system db.json","r")
database = json.load(file)
file.close()
breakage = 0
sleep_time = 0.5
bill_dictanry = {
    1 : random.randint(100,200),
    2 : random.randint(100,200),
    3 : random.randint(300,700),
    4 : random.randint(500,900)
}

print("***************************** Welcome to team 5 management system *****************************")

def log_reg():
    breakage = 0
    while True:
        print("Please login or create an account")
        print("Type [1] to login.\nType [2] to register.")
        user_input = int(input("Your choice: ").strip())
        if user_input == 1:
            id = int(input("Enter your id: "))
            password = int(input("Enter Your password: "))
            for item in database:
                if id == item["id"]:
                    if password == item["password"]:
                        sleep(sleep_time)
                        print(f"Welcome {str(item["username"]).capitalize()} to our bank.\n")
                        user_dictanary = item
                        breakage += 1
                        break
                    else:
                        print("Incorrect password, Access Denied.\n")
            if id != item["id"]:
                print("This account is not found please create an account, or try again.\n")

        elif user_input == 2:
            new_username = input("Enter your username: ")
            new_password = int(input("Enter your password: "))
            new_phonenumber = int(input("Enter your phone number: "))
            new_mail = input("Enter your E-mail: ")
            new_gender = input("Enter your gender: ")
            new_age = int(input("Enter your age: "))
            new_city = input("Enter your city: ")
            new_id = len(database) + 1
            new_account = {
                "username": new_username,
                "password": new_password,
                "id": new_id,
                "phoneNumber": new_phonenumber,
                "mail": new_mail,
                "gender": new_gender,
                "age": new_age,
                "city": new_city,
                "balance": 0
            }
            database.append(new_account)
            file = open("bank system db.json", "w")
            json.dump(database, file, indent=2)
            file.close()
            print(f"The account was added successfully & Your id is {new_id}.")
            sleep(sleep_time)
            print(f"Welcome {new_account["username"].capitalize()} to our bank.\n")
            user_dictanary = new_account
            breakage += 1

        if breakage == 1:
            breakage = 0
            break

log_reg()

while True:
    print("Now you can do some operations!\nPlease Enter Your Choice.")
    sleep(sleep_time)
    input_operation = int(input("Type [0] to Debosit.\nType [1] to Withdraw.\nType [2] to Transfer.\nType [3] to Pay bills.\nType [4] to Check balance and your info.\nType [5] to Exit System.\nYour Choice: "))
    if input_operation == 0:
        deposit_amount = input("Please enter the amount you want to deposit in this format '1 EGP'\n---> ").strip()
        splited_deposit = deposit_amount.split()
        fair = int(splited_deposit[0])
        if splited_deposit[1] == "EGP":
            user_dictanary["balance"] += fair
            file = open("bank system db.json","w")
            json.dump(database, file, indent=2)
            file.close()
            sleep(sleep_time)
            print(f"{deposit_amount} was deposited successfully.\nYour current balance is {user_dictanary["balance"]} EGP\n")
        elif splited_deposit[1] == "USD":
            fair *= 48
            user_dictanary["balance"] += fair
            file = open("bank system db.json","w")
            json.dump(database, file, indent=2)
            file.close()
            sleep(sleep_time)
            print(f"{deposit_amount} was deposited successfully.\nYour current balance is {user_dictanary["balance"]} EGP\n")
        elif splited_deposit[1] == "SAR":
            fair *= 12
            user_dictanary["balance"] += fair
            file = open("bank system db.json","w")
            json.dump(database, file, indent=2)
            file.close()
            sleep(sleep_time)
            print(f"{deposit_amount} was deposited successfully.\nYour current balance is {user_dictanary["balance"]} EGP\n")
        else:
            print("The input format isn't correct.\nTry again!\n")

    elif input_operation == 1:
        withdraw_amount = input("Please enter the amount you want to withdraw in this format '1 EGP'\n---> ").strip()
        splited_withdraw= withdraw_amount.split()
        wfair = int(splited_withdraw[0])
        if user_dictanary["balance"] != 0:
            if splited_withdraw[1] == "EGP":
                if wfair <=  user_dictanary["balance"]:
                    user_dictanary["balance"] -= wfair
                    file = open("bank system db.json","w")
                    json.dump(database, file, indent=2)
                    file.close()
                    sleep(sleep_time)
                    print(f"{withdraw_amount} was withdraw successfully.\nYour current balance is {user_dictanary["balance"]} EGP\n")
                else:
                    print("Sorry! your withdraw amount is greater than your balance!\nTry withdrawing appropriate amount.\n")
            elif splited_withdraw[1] == "USD":
                if wfair <= user_dictanary["balance"]:
                    wfair *= 48
                    user_dictanary["balance"] -= wfair
                    file = open("bank system db.json","w")
                    json.dump(database, file, indent=2)
                    file.close()
                    sleep(sleep_time)
                    print(f"{withdraw_amount} was withdraw successfully.\nYour current balance is {user_dictanary["balance"]} EGP\n")
                else:
                    print("Sorry! your withdraw amount is greater than your balance!\nTry withdrawing appropriate amount.\n")
            elif splited_withdraw[1] == "SAR":
                if wfair <= user_dictanary["balance"]:
                    wfair *= 12
                    user_dictanary["balance"] -= wfair
                    file = open("bank system db.json","w")
                    json.dump(database, file, indent=2)
                    file.close()
                    print(f"{withdraw_amount} was withdraw successfully.\nYour current balance is {user_dictanary["balance"]} EGP\n")
                else:
                    print("Sorry! your withdraw amount is greater than your balance!\nTry withdrawing appropriate amount.\n")
            else:
                print("The input format isn't correct.\nTry again!\n")
        else:
            print("Sorry! your withdraw amount is greater than your balance!\nTry withdrawing appropriate amount.\n")

    elif input_operation == 2:
        transfer_amount = int(input("Please enter the amount you want to transfer.\n---> "))
        transfer_id = int(input("please enter the id of the customer you want to transfer money to.\n---> "))
        if transfer_amount <= user_dictanary["balance"]:
            for j in database:
                if transfer_id == j["id"]:
                    user_dictanary["balance"] -= transfer_amount
                    j["balance"] += transfer_amount
                    file = open("bank system db.json", "w")
                    json.dump(database, file, indent=2)
                    file.close()
                    sleep(sleep_time)
                    print(f"Your current balance is {user_dictanary["balance"]} EGP\n")
                    break
            if transfer_id != j["id"]:
                print("This id isn't in the system database.\nTry again!\n")
        else:
            print("Sorry! your transfer amount is greater than your balance!\nTry transferring appropriate amount.\n")

    elif input_operation == 3:
        sleep(sleep_time)
        print("\nYou can pay your bills")
        bill_request = int(input("Type [1] to pay water bill.\nType [2] to pay gas bill.\nType [3] to pay electricity bill.\nType [4] to internet bill.\nYour Choice: "))
        bill = bill_dictanry[bill_request]
        bill_names = ["Water", "Gas", "Electricity", "Internet"]
        req = input(f"\nYour {bill_names[bill_request - 1]} bill amount is {bill}.\nAre you sure that you want to pay it? (yes / no): ").lower().strip()
        if req == "yes":
            if bill_dictanry[bill_request] <= user_dictanary["balance"]:
                print("ok, The payment operation is processing.")
                sleep(.5)
                print(".", end="")
                sleep(.5)
                print(".", end="")
                sleep(.5)
                print(".")
                sleep(sleep_time+1)
                user_dictanary["balance"] -= bill_dictanry[bill_request]
                file = open("bank system db.json", "w")
                json.dump(database, file, indent=2)
                file.close()
                print(f"The bill is successfully payed.\nYou have payed {bill} EGP for the {bill_names[bill_request - 1]} bill.\n")
            else:
                print(f"Sorry! The {bill_names[bill_request - 1]} bill amount is greater than your balance!\nDeposit more money to pay this bill.\n")
        elif req == "no":
            print("ok, return to the operations.\n")
        else:
            print("Invalid input, Please enter (y) for yes or (n) for no !\n")
    
    elif input_operation == 4:
        def info():
            password_attempt = int(input("Please enter your password to view your information: "))
            breakage = 0
            for item in database:
                if password_attempt == item["password"]:
                    breakage += 1
                if breakage == 1:
                    breakage = 0
                    break
                print("\n--- Your Account Information ---")

                print(f"Username: {item['username']}")

                print(f"ID: {item['id']}")

                print(f"Phone Number: {item['phoneNumber']}")

                print(f"Email: {item['mail']}")

                print(f"Gender: {item['gender']}")

                print(f"Age: {item['age']}")

                print(f"City: {item['city']}")

                print(f"\nCurrent Balance: {item['balance']} EGP\n")
                stop = int(input("Exit your information, press [1]: "))
                print()
                if stop != 1:
                    print("Invalid input, choose [1] if you want to exit.\n")
                    stop = input("Exit your information, press [1]")
            else:

                print("Incorrect password. Access denied.\n")

        info()

    elif input_operation == 5:
        stop_request = input("Are you sure that you want to exit the system? ((y) for yes / (n) for no): ").lower().strip()
        if stop_request == "y":
            print("ok, See you later!")
            break
        elif stop_request == "n":
            print("yup, continue with us, and with your operations!\n")
            continue
        else:
            print("Invalid input, Please enter (y) for yes or (n) for no !\n")

    else:
        print("Invalid input, Please follow the instructions!\n")
    sleep(1.5)
    print("loading",end="")
    sleep(.5)
    print(".",end="")
    sleep(.5)
    print(".",end="")
    sleep(.5)
    print(".")
    sleep(2)

