#python program 

def show_balance(balance):
    print(f"your balance is ${balance : .2f}")

def deposit():
    amount = float(input("enter anvamount to be deposited : "))

    if amount < 0:
        print("thats not a valid amount")
        return 0
    else:
        return amount

def withdraw(balance):
    amount = float(input("enter the amout to be wthdrawn : "))

    if amount > balance:
        print("insuffeient balance ")
        return 0

    if amount < 0:
        print("invalid amount  , amount shoukd be greater > 0")
        return 0
    else:
        return amount
def main():
    balance = 0
    is_running = True 

    while is_running:
        print("banking program ")
        print("1 . show balance")
        print("2 . deposit")
        print("3 . withdraw")
        print("4 . exit")

        choice = input("enter your choice")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposit()
        elif choice == '3':
            balance -= withdraw(balance)
        elif choice == '4':
            is_running = False
        else:
            print("it is not a valid choice")

    print("thank you have a nice day")

if __name__ == '__main__':
    main()
