
#////////////////////////////////////////////////////////////////

import json
import tkinter as tk
from tkinter import messagebox
from time import sleep

sleep_time = 0.4
database = []
categories = {}

def load_users():
    global database
    with open('db.json', 'r') as json_file:
        database = json.load(json_file)

def save_db():
    file = open("db.json", "w")
    json.dump(database, file, indent=2)
    file.close()



def load_categories():
    global categories
    with open('cat.json', "r") as json_file:
        categories = json.load(json_file)
        categories.update(categories.get("categories", {}))

def save_categories():
    file = open("cat.json", "w")
    json.dump(categories, file, indent=2)
    file.close()



# algorithms
def bubble_sort_price(mylist , reverse = False):
    num = len(mylist)
    result = mylist[:]
    for i in range(num):
        for j in range(0 , num-i-1):
            if reverse:
                if result[j]['price'] < result[j+1]['price'] :
                    result[j], result[j+1] = result[j+1], result[j]
            else:
                if result[j]['price'] > result[j+1]['price'] :
                    result[j], result[j+1] = result[j+1], result[j]
    return result


def bubble_sort_name(mylist , reverse = False):
    num = len(mylist)
    result = mylist[:]
    for i in range(num):
        for j in range(0 , num-i-1):
            name1 = result[j]['name'].lower()
            name2 = result[j+1]['name'].lower()
            if reverse:
                if name1 < name2 :
                    result[j], result[j+1] = result[j+1], result[j]
            else:
                if name1 > name2 :
                    result[j], result[j+1] = result[j+1], result[j]
    return result

def bubble_sort_by_attr(mylist, attr, reverse=False):
    result = mylist[:]
    n = len(result)
    for i in range(n):
        for j in range(0, n - i - 1):
            val1 = str(result[j].get(attr, "")).lower()
            val2 = str(result[j+1].get(attr, "")).lower()
            if reverse:
                if val1 < val2:
                    result[j], result[j+1] = result[j+1], result[j]
            else:
                if val1 > val2:
                    result[j], result[j+1] = result[j+1], result[j]
    return result

def binary_search(mylist, target):
    target = target.strip().lower()
    left = 0
    right = len(mylist) - 1
    while left <= right:
        mid = (left + right) // 2
        mid_name = mylist[mid]['name'].strip().lower()
        if mid_name == target:
            return mid
        elif mid_name < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1






# Register
def register():
    global database
    print()
    sleep(sleep_time)
    username = input("Enter username: ")
    password = input("Enter password: ")
    mail = input("Enter email: ")
    governorate = input("Enter governorate: ")

    new_user = {
        "id": len(database) + 1,
        "username": username,
        "password": password,
        "mail": mail,
        "governorate": governorate,
        "status": "user",
        "cart": []
    }

    database.append(new_user)
    save_db()
    print("Account created successfully.")
    print()
    return new_user




# Login
def login():
    global database
    print()
    sleep(sleep_time)
    mail = input("Enter your email: ").lower()
    password = input("Enter your password: ")
    print()
    sleep(sleep_time)
    if mail == "admin@gmail.com" and password == "admin123":
        return {"name": "admin", "is_admin": True}
    for user in database:
        if user['mail'] == mail and user['password'] == password:
            return user
    print("Email or password incorrect.")
    return None





# Admin Panel
def view_products():
    if not categories:
        sleep(sleep_time)
        print("No categories defined.")
        return
    for cat , items in categories.items():
        sleep(sleep_time)
        print("------------------")
        print(f"Category {cat}:")
        if not items:
            sleep(sleep_time)
            print("No items yet.")
        else:
            for product in items:
                sleep(sleep_time)
                print(f"  -  {product['name']} | {product['price']}")



load_categories()
def admin_page():
    global categories
    while True:
        sleep(sleep_time)
        print()
        print("\t*** Admin Page ***")
        print("[1] Add Item")
        print("[2] Update Item")
        print("[3] View Products")
        print("[4] Exit")
        sleep(sleep_time)
        choice = input("Your choice: ")
        sleep(sleep_time)

        if choice == "1":
            cat = input("Enter category (home appliances/electronics/clothes/books/sports): ").lower()
            sleep(sleep_time)
            if cat not in categories:
                categories[cat] = []
            name = input("Enter item name: ").lower()
            price = int(input("Enter price: "))
            sleep(sleep_time)
            categories[cat].append({"name": name, "price": price})
            save_categories()
            print("Item added successfully.")

        elif choice == "2":
            index = 1
            cat = input("Enter category: ").strip()
            sleep(sleep_time)
            if cat not in categories.keys():
                print("Category not found.")
                continue

            for item in categories[cat]:
                print(index, ". ", item["name"], " - ", item["price"])
                index += 1
            idx = int(input("Choose item number to update: ")) - 1
            if 0 <= idx < len(categories[cat]):
                new_price = int(input("Enter new price: "))
                sleep(sleep_time)
                categories[cat][idx]["price"] = new_price
                print("Item updated successfully.")
                sleep(sleep_time)
            else:
                print("Invalid item number.")

        elif choice == "3":
                view_products()
                sleep(sleep_time)


        elif choice == "4":
            exit()
            sleep(sleep_time)

# Cart
def calc_delivery(governorate):
    distances = {
        "cairo": 0,
        "giza": 20,
        "alexandria": 220,
        "luxor": 650,
        "aswan": 850,
        "suez": 130
    }
    base_fee = 20
    km_price = 0.5
    distance = distances.get(governorate, 200)
    return base_fee + distance * km_price

def view_cart(user):
    cart = user.get("cart", [])
    if not cart:
        print()
        print("Your cart is empty.")
        print()
        sleep(sleep_time)
        return

    print("\t**** Your Cart ****")
    print()
    sleep(sleep_time)
    total = 0
    for i, item in enumerate(cart, 1):
        print(f"{i}. {item['name']} | Price: {item['price']} | Brand: {item.get('brand', '-')}, Year: {item.get('model_year', '-')}")
        total += item['price']

    print(f"Subtotal: {total} EGP")
    governorate = user.get("governorate", "cairo").lower()
    delivery_fees = calc_delivery(governorate)
    print(f"Delivery: {delivery_fees} EGP")
    print(f"Total: {total + delivery_fees} EGP")
    print()


def show_products(products):
    for product in products:
        print(f" -  name : {product['name']}  |  price : {product['price']}")



def category_menu(user , cat_name):
    while True:
        print()
        print("\t*** Category Menu ***")
        print()
        sleep(sleep_time)
        print("[1] show default")
        print("[2] Sort by price asc")
        print("[3] Sort by price desc")
        print("[4] Search by name")
        print("[5] Add to cart")
        print("[6] View cart")
        print("[7] Back")
        sleep(sleep_time)

        choice = input("Your choice: ").strip()
        print()
        sleep(sleep_time)
        products = categories[cat_name]

        if choice == "1":
            show_products(products)

        elif choice == "2":
            sorted_products = bubble_sort_price(products , reverse = False)
            show_products(sorted_products)

        elif choice == "3":
            sorted_products = bubble_sort_price(products , reverse = True)
            show_products(sorted_products)

        elif choice == "4":
            name = input("Enter product name: ").strip()
            sleep(sleep_time)
            sorted_names = bubble_sort_name(products)
            search = binary_search(sorted_names, name)
            if search >= 0:
                print("Found :" , sorted_names[search] )
            else:
                print("not found!")


        elif choice == "5":
            idx = int(input("Enter product number to add to cart: ")) - 1
            sleep(sleep_time)
            if 0 <= idx < len(products):
                user['cart'].append(products[idx])
                save_db()
                print("Item added to cart.")
            else:
                print("Invalid product number.")

        elif choice == "6":
            view_cart(user)
            sleep(sleep_time)



        elif choice == "7":
            return
        sleep(sleep_time)



def home_menu(user):
    while True:
        print()
        print("\t*** Home Menu ***")
        print()
        sleep(sleep_time)
        for i, c in enumerate(categories.keys() , 1):
            print(f"{i} . {c}")
        print("a . View cart")
        if user.get("is_admin"):
            print("b . Admin panal")
        print("c . logout")

        choice = input("Your choice: ").strip().lower()
        if choice == "a":
            print("\t--cart--")
            view_cart(user)
        elif choice == "b" and user.get("is_admin"):
            admin_page()
        elif choice == "c":
            return
        else:
            try:
                cat = list(categories.keys())[int(choice) - 1]
                category_menu(user, cat)
            except:
                print("Invalid choice.")


#Main
# while True:
#     load_users()
#     load_categories()
#     print()
#     print("\t***Have a good one***")
#     print()
#     sleep(sleep_time)
#     print("[1] Login")
#     print("[2] Register")
#     print("[3] Exit")
#     sleep(sleep_time)
#     choice = input("Your choice: ")
#     print()
#     sleep(sleep_time)

#     if choice == "1":
#         user = login()
#         if user:
#             home_menu(user)
#     elif choice == "2":
#         user = register()
#     elif choice == "3":
#         print("Goodbye!")
#         break
#     else:
#         print("Invalid choice")

#////////////////////////////////////////////////////////////////

#GUI --->

root = tk.Tk()
root.title("Online Shopping System")
root.geometry("400x400")


def gui_login():
    mail = entry_mail.get().strip().lower()
    password = entry_pass.get().strip()

    if mail == "admin@gmail.com" and password == "admin123":
        messagebox.showinfo("Login", "Welcome Admin!")
        user = {"name": "admin", "is_admin": True}
        return

    for user in database:
        if user["mail"] == mail and user["password"] == password:
            messagebox.showinfo("Login", f"Welcome {user["username"]}")
            return

    messagebox.showerror("Error", "Email or password incorrect.")

def gui_register():
    username = entry_user.get().strip()
    mail = entry_mail.get().strip().lower()
    password = entry_pass.get().strip()
    governorate = entry_gov.get().strip()

    if not username or not mail or not password or not governorate:
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    new_user = {
        "id": len(database) + 1,
        "username": username,
        "password": password,
        "mail": mail,
        "governorate": governorate,
        "status": "user",
        "cart": []
    }

    database.append(new_user)
    save_db()
    messagebox.showinfo("Register", "Account created successfully")


tk.Label(root, text="Email:").pack(pady=5)
entry_mail = tk.Entry(root)
entry_mail.pack(pady=5)

tk.Label(root, text="Password:").pack(pady=5)
entry_pass = tk.Entry(root, show="*")
entry_pass.pack(pady=5)

tk.Label(root, text="Username (register only):").pack(pady=5)
entry_user = tk.Entry(root)
entry_user.pack(pady=5)

tk.Label(root, text="Governorate (register only):").pack(pady=5)
entry_gov = tk.Entry(root)
entry_gov.pack(pady=5)

tk.Button(root, text="Login", width=15, command=gui_login).pack(pady=10)
tk.Button(root, text="Register", width=15, command=gui_register).pack(pady=10)

root.mainloop()


#////////////////////////////////////////////////////////////////