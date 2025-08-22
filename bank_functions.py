balance = 0
def display_menu():
    print('\nATMMenu')
    print("1.credit")
    print("2.debit")
    print("3.show balance")
    print("4.exit")
   
def get_choice():
    return input("enter a number: ")
def credit():
    global balance
    amount = float(input("Enter Amount: "))
    if amount <= 0:
        print("Enter a valid amont")
    else:
        balance +=amount
        print(f"succesfully credited {amount}")
def debit():
    global balance
    amount = float(input("Enter Amount: "))
    if amount>balance:
        print("Insufficient balance")
    else:    
        balance -=amount
        print(f"balance is {balance}")
def show_balance():
    print(f"Sufficient Balance is {balance}")
    
    
def main():
    while True:
        display_menu()
        choice = get_choice()
        if choice == '1':
            credit()
        elif choice == '2':
             debit()
        elif choice == '3':
            show_balance()
        elif choice == '4':
            print("Thankyou for using ATM")
            break
        else:
            print('invalid choice')
main()

