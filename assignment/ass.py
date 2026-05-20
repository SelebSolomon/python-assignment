# ================= USER DATA =================

users = {
    "3045678912": {
        "name": "Solomon Adewale",
        "pin": "1234",
        "balance": 245680.50,
        "savings_balance": 112340.00,
        "bvn": "22198765432",
        "phone": "08012345678",
        "email": "solomon@altebyte.com",
        "account_type": "FirstCurrent Plus",
        "card_number": "**** **** **** 4521",
        "card_status": "active",
    }
}

print("        Opay... Beyond Banking")
print("1. Login")

option = input("Enter option: ")

# ================= LOGIN =================

if option == "1":

    print("\n======= LOGIN =======")
    account_number = input("Enter Account Number: ")
    pin = input("Enter PIN: ")

    if account_number in users and users[account_number]["pin"] == pin:

        user = users[account_number]
        print("\nLogin Successful")
        print("Welcome,", user["name"])

        while True:
            print("\n======= DASHBOARD =======")
            print("1. Transfer")
            print("2. Airtime&Data")
            print("3. Betting&Utilities")
            print("4. Total Assets")
            print("5. Add Money")
            print("6. OWealth")
            print("7. SMS Alert")
            print("8. Card")
            print("99. Next")

            dashboard_option = input("Choose option: ")

            # ================= 1. TRANSFER =================
            if dashboard_option == "1":

                print("\nTransfer")
                print("1. Transfer to Opay Account")
                print("2. Transfer to Bank Account")
                print("9. Back")

                transfer_option = input("Choose option: ")

                if transfer_option == "1":

                    print("\nSelect recent or enter 10-digit account number")
                    print("1. SHEBA DANIEL - 9003987655")
                    print("2. SHEBA DANIEL - 9003987655")

                    choice = input("Choose option: ")

                    if choice in ["1", "2"]:
                        receiver_account = "9003987655"
                        receiver_name = "SHEBA DANIEL"
                    elif len(choice) == 10 and choice.isdigit():
                        receiver_account = choice
                        receiver_name = "Unknown Account"
                    else:
                        print("Invalid option")
                        continue

                    amount = float(input("Enter amount ₦: "))

                    if amount <= user["balance"]:
                        user["balance"] -= amount
                        print(f" ₦{amount} sent to {receiver_name}")
                    else:
                        print(" Insufficient balance")

                elif transfer_option == "2":

                    bank_account = input("Enter 10-digit bank account: ")

                    if len(bank_account) == 10 and bank_account.isdigit():
                        amount = float(input("Enter amount ₦: "))
                        if amount <= user["balance"]:
                            user["balance"] -= amount
                            print(f" ₦{amount} sent to {bank_account}")
                        else:
                            print(" Insufficient balance")
                    else:
                        print("Invalid bank account")

            # ================= AIRTIME & DATA =================
            elif dashboard_option == "2":

                print("\nAirtime & Data")
                phone = input("Enter phone number: ")
                amount = float(input("Enter amount ₦: "))

                if amount <= user["balance"]:
                    user["balance"] -= amount
                    print(f" ₦{amount} recharge successful for {phone}")
                else:
                    print(" Insufficient balance")

            # =================  BETTING & UTILITIES =================
            elif dashboard_option == "3":

                print("\nBetting & Utilities")
                print("Service coming soon 🚧")

            # ================= 4. TOTAL ASSETS =================
            elif dashboard_option == "4":

                print("\n====== TOTAL ASSETS ======")
                print("Wallet Balance: ₦", user["balance"])
                print("Savings Balance: ₦", user["savings_balance"])

            # ================= 5. ADD MONEY =================
            elif dashboard_option == "5":

                amount = float(input("Enter amount to add ₦: "))
                user["balance"] += amount
                print(f" ₦{amount} added successfully")

            # ================= 6. OWEALTH =================
            elif dashboard_option == "6":

                print("\nOWealth")
                print("Savings Balance: ₦", user["savings_balance"])

            # ================= 7. SMS ALERT =================
            elif dashboard_option == "7":

                print("\nSMS Alert")
                print("SMS Alert is active ")

            # ================= 8. CARD =================
            elif dashboard_option == "8":

                print("\nCard Details")
                print("Card:", user["card_number"])
                print("Status:", user["card_status"])

            # ================= 99. NEXT =================
            elif dashboard_option == "99":
                print("\nMore features coming soon ")

            else:
                print("Invalid option")

    else:
        print(" Invalid account number or PIN")

else:
    print("Invalid option selected")