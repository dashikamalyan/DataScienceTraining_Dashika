#dataset of world cup of 2021 and 2027


# World Cup Dataset using Dictionary

# world_cup = {
#     "2021": {
#         "Host": "UAE & Oman",
#         "Winner": "Australia",
#         "Runner-up": "New Zealand"
#     },

#     "2027": {
#         "Host": "South Africa, Zimbabwe & Namibia",
#         "Winner": "Not Decided",
#         "Runner-up": "Not Decided"
#     }
# }

# year = input("Enter World Cup Year (2021 or 2027): ")

# if year in world_cup:
#     print("\nWorld Cup Details")
#     print("Host       :", world_cup[year]["Host"])
#     print("Winner     :", world_cup[year]["Winner"])
#     print("Runner-up  :", world_cup[year]["Runner-up"])
# else:
#     print("Invalid Year!")

    #dictionary


# students={"name":"dashika","age":19,"city":"delhi"}
# print(students)
# print(students.get("name"))
# print(students["age"])

#World Cup Dataset using Dictionary


# world_cup = {
#     "2021": {
#         "host":"UAE & Oman",
#         "winner":"Australia",
#         "runner-up":"New Zealand"
#     },
#     "2027":{
#         "host":"South Africa, Zimbabwe & Namibia",
#         "winner":"Not Decided",
#         "runner-up":"Not Decided"
#     }
# }
# year= input("Enter World Cup Year (2021 or 2027): ")
# if year in world_cup:
#     print("\nworld cup details")
#     print("host:",world_cup[year]["host"])
#     print("winner:",world_cup[year]["winner"])
#     print("runner-up:",world_cup[year]["runner-up"])
# else:
#     print("Invalid Year!")

    # atm machine using dictionary showing transactions languages and etc

    # ATM Machine using Dictionary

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