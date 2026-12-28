balance = 200000
def withdraw(amount):
    global balance
    if amount <= balance and amount>0:
        balance = balance - amount
        print("withdraw successful")
        print("your current balance is:",balance)
    else:
        print("Insufficient balance")

def deposit(amount): 
    global balance 
    if amount<0:
        print("Invalid amount,deposit amount should be greater than 0")
    else:
        balance = balance + amount
        print("deposit successful")
        print("your current balance is:",balance)

def balance_check():
    return balance

def change_pin(card_no,pin):
    if card_no==123456789 and pin == 1234:
        pin = int(input("enter new pin: "))
        print("pin changed successfully")
        print("your new pin is:",pin)
        return pin
    else:
         return "please enter valid card credentials"
    
