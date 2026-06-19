# A Banking Portal Program Which Includes Creating Account, Logging Account, Deposit, Withdraw, Check Balance And Transaction History

import json
from datetime import datetime

class Bank:

    FILE = "customers.json"

    def __init__(self):
        self.current_user = None

    def load_data(self):
        try:
            with open(self.FILE,"r") as file:
                return json.load(file)
        except FileNotFoundError:
            return {}

    def save_data(self,data):
        with open(self.FILE,"w") as file:
            json.dump(data, file, indent=4)

    def create_account(self):
        data = self.load_data()

        username = input("Enter Username : ")

        if username in data:
            print("Error: Username Already Exists...!")
            return

        while True:
            pin = input("Enter PIN(Size 4) : ")

            if pin.isdigit() and len(pin) == 4:
                break
            print("Error: Only Digits & Size Must Be 4...!")

        data[username] = {
            "pin": pin,
            "balance": 0,
            "history": [
                f"Account Created : [{datetime.now()}]"
            ]
        }

        self.save_data(data)
        print("Account Created Successfully...!")

    def login(self):
        data = self.load_data()

        username = input("Enter Username : ")

        if username not in data:
            print("Error: Username Not Found...!")
            return

        pin = input("Enter PIN : ")

        if pin != data[username]["pin"]:
            print("Error: Wrong PIN...!")
            return

        self.current_user = username

        print("Logged In Successfully...!")
        self.operations()

    def operations(self):

        actions = {
            "1": self.deposit,
            "2": self.withdraw,
            "3": self.check_balance,
            "4": self.transaction_history
        }

        while True:
            print("\n-----------------------------------------------------------------")

            print("1 : For Deposit")
            print("2 : For Withdraw")
            print("3 : For Check Balance")
            print("4 : For Transaction History")
            print("5 : For Exit...!")

            choice = input("Enter Your Choice : ")

            if choice == "5":
                print("Logged Out...!")
                break

            if choice in actions:
                actions[choice]()
            else:
                print("Error: Enter Valid Choice...!")

    def deposit(self):
        data = self.load_data()

        damount = input("Enter Amount : ")

        if damount.isdigit() != True:
            print("Error: Only Digits...!")
            return

        data[self.current_user]["balance"] += int(damount)
        data[self.current_user]["history"].append(
            f"[{damount}] Deposited : {datetime.now()}"
        )

        self.save_data(data)

        print(f"[{damount}] Deposited Successfully...!")

    def withdraw(self):
        data = self.load_data()

        wamount = input("Enter Amount : ")

        if wamount.isdigit() != True:
            print("Error: Only Digits...!")
            return

        balance = data[self.current_user]["balance"]

        if int(wamount) > balance:
            print("Error: Insufficient Balance...!")
            return

        data[self.current_user]["balance"] -= int(wamount)
        data[self.current_user]["history"].append(
            f"[{wamount}] Withdrawn : {datetime.now()}"
        )

        self.save_data(data)

        print(f"[{wamount}] Withdrawn Successfully...!")

    def check_balance(self):
        data = self.load_data()
            
        print("Current Balance : ",data[self.current_user]["balance"])

    def transaction_history(self):
        data = self.load_data()
            
        print("\nTransaction History \n")

        for item in data[self.current_user]["history"]:
            print(item)
        

bank = Bank()

while True:
    print("-----------------------------------------------------------------")
    ope = input("Create Account(N) Or Login(O) or Exit(E): ").upper()
    if(ope == "N"):
        bank.create_account()
    elif(ope == "O"):
        bank.login()
    elif(ope == "E"):
        print("Exited From The Banking Portal...!")
        print("Thank You For Using Our Banking Portal...!")
        print("Have A Good Day...!")
        break
    else:
        print("Error: InValid Input....")

