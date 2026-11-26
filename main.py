import random
from pathlib import Path
import json


class Bank: 
    database = 'data.json'
    data = []
    try:
        if Path(database).exists():
            with open(database, 'r', encoding='utf-8') as fs:
                data = json.load(fs)
        else:
            print("file not found")
    except (FileNotFoundError, json.JSONDecodeError) as error:
        print(f"Error: {error}")

    @classmethod
    def update(cls):
        with open(Bank.database, 'w', encoding='utf-8') as fs:
            json.dump(Bank.data, fs)
    @classmethod
    def __generate_account_number(cls):
        alphabet = random.choice(string.ascii_letters)
        num = random.choices(string.digits, k=3)
        symbol = random.choice("!@#$%^&*()",k=1)
        id = alphabet + num + symbol
        random.shuffle()
        return"".join(id)

    def create_account(self):
        try:
            age = int(input("Enter your age: "))
        except ValueError:
            print("You are not eligible to create an account")
            return

        pin = input("Enter your 4 number pin: ").strip()
        info = {
            "name": input("Enter your name: ").strip(),
            "age": age,
            "email": input("Enter your email: ").strip(),
            "pin": pin,
            "account_number": Bank.__generate_account_number(),
            "balance": 0
        }
        if age < 18 or len(pin) != 4 or not pin.isdigit():
            print("You are not eligible to create an account")
        else:
             print("Account created successfully")
             for i in info:
                    print(f"{i}: {info[i]}")
             print("Your account number is(notedown please): ", info   ["account_number"])
             
             Bank.data.append(info)
             Bank.update()

    



user=Bank()
print("Press 1 for creating an account")
print("Press 2 for depositing money")
print("Press 3 for withdrawing money")
print("Press 4 for details")
print("Press 5 for updating account")
print("Press 6 for deleting account")

check=int(input("Enter your choice: "))
if check == 1:
    user.create_account()
elif check == 2:
    user.deposit()
elif check == 3:
    user.withdraw()
elif check == 4:
    user.details()
elif check == 5:
    user.update_account()
elif check == 6:
    user.delete_account()
else:
    print("Invalid choice")