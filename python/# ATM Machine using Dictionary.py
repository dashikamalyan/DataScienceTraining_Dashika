# ATM Machine using Dictionary

atm = {
    "Name": "Rahul",
    "PIN": 1234,
    "Balance": 10000,
    "Transactions": []
}

print("===== WELCOME TO ATM =====")

language = input("Choose Language (English/Hindi): ")
print("Language Selected:", language)

pin = int(input("Enter Your PIN: "))

if pin == atm["PIN"]:

    while True:

        print("\n===== MENU =====")
        print("1. Balance Enquiry")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Change PIN")
        print("5. Transaction History")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Current Balance =", atm["Balance"])

        elif choice == 2:
            amount = int(input("Enter Deposit Amount: "))
            atm["Balance"] += amount
            atm["Transactions"].append("Deposited ₹" + str(amount))
            print("Deposit Successful")
            print("New Balance =", atm["Balance"])

        elif choice == 3:
            amount = int(input("Enter Withdraw Amount: "))

            if amount <= atm["Balance"]:
                atm["Balance"] -= amount
                atm["Transactions"].append("Withdrawn ₹" + str(amount))
                print("Please Collect Your Cash")
                print("Remaining Balance =", atm["Balance"])
            else:
                print("Insufficient Balance")

        elif choice == 4:
            new_pin = int(input("Enter New PIN: "))
            atm["PIN"] = new_pin
            print("PIN Changed Successfully")

        elif choice == 5:
            print("\nTransaction History")

            if len(atm["Transactions"]) == 0:
                print("No Transactions Yet")
            else:
                for t in atm["Transactions"]:
                    print(t)

        elif choice == 6:
            print("Thank You for Using ATM")
            break

        else:
            print("Invalid Choice")

else:
    print("Incorrect PIN")