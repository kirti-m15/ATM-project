import datetime

print("Welcome to ATM Machine")

password = 7890
balance = 10000
transactions = []
attempt = 0
max_attempt = 3

# PIN Authentication
while attempt < max_attempt:
    pin = int(input("Enter your 4-digit pin: "))

    if pin == password:
        print("\nAccess granted")
        break
    else:
        attempt += 1
        remaining = max_attempt - attempt
        print("Incorrect pin! Attempts left:", remaining)

        if remaining == 0:
            print("Account blocked! Please try again later.")
            exit()

# ATM Menu
while True:
    print("\nSelect an option to perform-----")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Mini Statement")
    print("5. Exit")

    choice = int(input("Enter number (1/2/3/4/5): "))

    if choice == 1:
        print("Current Balance: Rs", balance)

    elif choice == 2:
        deposit = int(input("Enter amount to deposit: Rs "))
        balance += deposit
        time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        transactions.append((time, f"Deposited Rs {deposit}"))
        print("Deposit successful. New balance: Rs", balance)

    elif choice == 3:
        withdraw = int(input("Enter amount to withdraw: Rs "))
        if withdraw <= balance:
            balance -= withdraw
            time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            transactions.append((time, f"Withdrawn Rs {withdraw}"))
            print("Withdrawal successful. Remaining balance: Rs", balance)
        else:
            print("Insufficient funds!")

    elif choice == 4:
        print("\n---- MINI STATEMENT ----")
        if not transactions:
            print("No transactions yet!")
        else:
            for t in transactions:
                print(f"{t[0]} -> {t[1]}")
        print("Available balance: Rs", balance)

    elif choice == 5:
        print("Thank you for using ATM Machine! Please visit again.")
        break

    else:
        print("Invalid input. Please select 1-5.")



    