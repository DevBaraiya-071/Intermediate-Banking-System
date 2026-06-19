# A Program That Implements The Banking System.
# Operations That Will Be Done Through This Will Be Create Acc, Deposit/Withdraw, Check Balance, Transaction History.

from datetime import datetime

class Bank:
    
    def __init__(self):
        self.name = None
        self.password = None
        self.balance = 0
        self.line = None

    def create_Account(self):
        self.name = input("Enter Your Name : ")
        while True:
            self.password = input("Enter Your Pin(Size 4) : ")
            PIN = self.password.isdigit()
            if(PIN == True and len(str(self.password)) == 4):
                print("Congratulations! Account Created Successfully...!")
                with open(f"{self.name}_Data.txt","a+") as dfile:
                    now = datetime.now()
                    dfile.write(f"Account Created : [{now}]\n")
                break
            else:
                print("Error: Only Digits & Size Must Be 4...!")
        with open("Cust_Details.txt","a+") as file1:
            file1.write(self.name+" "+str(self.password)+" "+str(self.balance)+" "+"\n")

    
    def login(self):
        found = False
        self.line = 0
        
        while True:
            self.name = input("Enter Username : ")

            with open("Cust_Details.txt","r") as file2:
                for line in file2:
                    data = line.strip().split(" ")

                    f_Username = data[0]
                    f_Password = data[1]
                    self.line += 1

                    if(self.name == f_Username):
                        found = True
                        self.balance = int(data[2])
                        while True:
                            self.password = input("Enter PIN : ")
                            PIN = self.password.isdigit()
                            if(PIN == True and len(self.password) == 4):
                                if(self.password == f_Password):
                                    print("Loged In Succesfully....!")
                                    self.Operations()
                                    break
                                else:
                                    print("Wrong PIN...!")
                            else:
                                print("Error: Only Digits & Size Must Be 4...!")
                    else:
                        continue
                    break
                if (found == False):
                    print("Error: Username Not Found...!")
                    break
            break

    def Operations(self):

        while True:
            print("-----------------------------------------------------------------")
            print("[1] For Deposit Money")
            print("[2] For Withdraw Money")
            print("[3] For Check Balance")
            print("[4] For Transaction History")
            print("[5] For Logging Out...!")
            print("-----------------------------------------------------------------")

            ope = input("What Would You Like To DO ? : ")
            if(ope == "1"):
                self.Deposit()
            elif(ope == "2"):
                self.Withdraw()
            elif(ope == "3"):
                self.Check_Balance()
            elif(ope == "4"):
                self.Transaction_History()
            elif(ope == "5"):
                print("Logged Out Successfully...!")
                break
            else:
                print("Error: Enter Valid Input...!")

    def Deposit(self):
        while True:
            d_amount = input("Enter Amount : ")

            if(d_amount.isdigit() == True):
                
                with open("Cust_Details.txt","r") as file3:
                    data = file3.readlines()

                    u_data = data[self.line-1].strip().split(" ")

                    self.balance += int(d_amount)
                    u_data[2] = str(self.balance)

                    data[self.line-1] = " ".join(u_data) + "\n"

                    with open("Cust_Details.txt","w") as file4:
                        file4.writelines(data)
                print(f"[{d_amount}] Deposited Successfully...!")
                with open(f"{u_data[0]}_Data.txt","a+") as ddata:
                    dtime = datetime.now()
                    ddata.write(f"[{d_amount}] Deposited On : [{dtime}]\n")
                break
            else:
                print("Error: Amount Should be In Digits...!")

    def Withdraw(self):
        while True:
            w_amount = input("Enter Amount : ")

            if(w_amount.isdigit() == True):
                with open("Cust_Details.txt","r") as file5:
                    data = file5.readlines()

                    u_data = data[self.line-1].strip().split(" ")

                    balance = int(u_data[2])
                    
                    if(int(w_amount) <= balance):
                        
                        self.balance -= int(w_amount)
                        u_data[2] = str(self.balance)

                        data[self.line-1] = " ".join(u_data) + "\n"

                        with open("Cust_Details.txt","w") as file6:
                            file6.writelines(data)
                        print(f"[{w_amount}] Withdrawn Successfully...!")
                        with open(f"{u_data[0]}_Data.txt","a+") as wdata:
                            wtime = datetime.now()
                            wdata.write(f"[{w_amount}] Withdrawn On : [{wtime}]\n")
                        break
                    else:
                        print("Error: Insufficient Balance...!")
                        break
            else:
                print("Error: Amount Should Be In Digits...!")

    def Check_Balance(self):
        a_balance = None
        
        with open("Cust_Details.txt","r") as file7:
            data = file7.readlines()

            u_data = data[self.line-1].strip().split(" ")
            a_balance = u_data[2]
            
        print("Balance : ",a_balance)

    def Transaction_History(self):
        with open("Cust_Details.txt","r") as file8:
            data = file8.readlines()

            u_data = data[self.line-1].strip().split(" ")
            self.name = u_data[0]
        with open(f"{self.name}_Data.txt","r") as rdata:
            data = rdata.read()

            thistory = data.strip()

            print(thistory)



with open("Cust_Details.txt","a") as file:
    None

Cust = Bank()

while True:
    print("-----------------------------------------------------------------")
    customer = input("Create Account(N) Or Login(O) or Exit(E): ")
    if(customer == "N" or customer == "n"):
        Cust.create_Account()
    elif(customer == "O" or customer == "o"):
        Cust.login()
    elif(customer == "E" or customer == "e"):
        print("Exited From The Banking Portal...!")
        print("Thank You For Using Our Banking Portal...!")
        print("Have A Good Day...!")
        break
    else:
        print("Error: InValid Input....")

