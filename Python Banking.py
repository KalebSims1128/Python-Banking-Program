# Python Banking Program

def show_balance(balance):                         # function to display current balance
    print("**********************")                 # top border
    print(f"Your balance is {balance:.2f}")        # show balance with 2 decimal places
    print("**********************")                 # bottom border

def deposit():                                     # function to deposit money
    print("**********************")                 # top border
    amount = float(input("Enter amount to be deposited: "))  # get deposit amount
    print("**********************")                 # bottom border

    if amount < 0:                                 # check if amount is negative
        print("**********************")             # border
        print("That's not a valid amount")         # error message
        print("**********************")             # border
        return 0                                   # return 0 so balance does not change
    else:
        return amount                              # return valid deposit amount

def withdraw(balance):                             # function to withdraw money
    print("**********************")                 # top border
    amount = float(input("Enter amount to be withdraw: "))   # get withdrawal amount
    print("**********************")                 # bottom border

    if amount > balance:                           # check if withdrawal is greater than balance
        print("**********************")             # border
        print("Insufficient funds")                # error message
        print("**********************")             # border
        return 0                                   # return 0 so nothing is withdrawn
    elif amount < 0:                               # check if amount is negative
        print("**********************")             # border
        print("Amount must be greater than 0")     # error message
        print("**********************")             # border
        return 0                                   # return 0 so balance does not change
    else:
        return amount                              # return valid withdrawal amount


def main():                                        # main function for program
    balance = 0                                    # starting balance
    is_running = True                              # controls loop

    while is_running:                              # keep program running until user exits
        print("*******************")               # menu border
        print("   Banking Program  ")             # title
        print("   1.Show Balance ")               # option 1
        print("   2.Deposit ")                    # option 2
        print("   3.Withdraw ")                   # option 3
        print("   4.Exit ")                       # option 4
        print("*******************")               # menu border

        choice = input("Enter your choice (1-4): ")  # get user menu choice

        if choice == '1':                          # if user chooses show balance
            show_balance(balance)                  # call balance function
        elif choice == '2':                        # if user chooses deposit
            balance += deposit()                   # add returned deposit amount to balance
        elif choice == '3':                        # if user chooses withdraw
            balance -= withdraw(balance)           # subtract returned withdrawal amount
        elif choice == '4':                        # if user chooses exit
            is_running = False                     # stop loop
        else:
            print("Invalid choice")                # invalid menu option

    print("Thank you! Have a nice day!")           # goodbye message

if __name__ == '__main__':                         # run main only if this file is executed directly
    main()                                         # start program
