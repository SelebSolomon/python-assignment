#   FIRSTBANK NIGERIA — Console Banking App
#   Assignment: Complete if/else flow
#   Language: Python 3
# ============================================================
 


 
 
# ─────────────────────────────────────────────
#   MOCK DATABASE — existing users
# ─────────────────────────────────────────────
from datetime import datetime
import random
import string
import time


users = {
    "3045678912": {
        "name": "Solomon Adewale",
        "pin": "1234",
        "balance": 245680.50,
        "savings_balance": 112340.00,
        "loan_balance": 50000.00,
        "bvn": "22198765432",
        "phone": "08012345678",
        "email": "solomon@altebyte.com",
        "account_type": "FirstCurrent Plus",
        "card_number": "**** **** **** 4521",
        "card_status": "active",
        "transactions": [
            {"date": "15-May-2026", "desc": "POS Purchase - Shoprite",      "amount": -4200,   "type": "debit"},
            {"date": "14-May-2026", "desc": "Salary Credit - AlteByte Ltd", "amount": 320000,  "type": "credit"},
            {"date": "12-May-2026", "desc": "Transfer to Chidi Okafor",     "amount": -15000,  "type": "debit"},
            {"date": "10-May-2026", "desc": "USSD Airtime Purchase",        "amount": -2000,   "type": "debit"},
            {"date": "08-May-2026", "desc": "Interest Credit - Savings",    "amount": 1120,    "type": "credit"},
        ]
    }
}
 
# ─────────────────────────────────────────────
#   HELPER FUNCTIONS
# ─────────────────────────────────────────────
 
def fmt(amount):
    """Format number as Nigerian Naira."""
    return f"₦{abs(amount):,.2f}"
 
def generate_ref():
    """Generate a random transaction reference."""
    return "TXN" + "".join(random.choices(string.digits, k=8))
 
def separator(char="─", length=52):
    print(char * length)
 
def header(title):
    separator("═")
    print(f"  {title}")
    separator("─")
 
def pause():
    time.sleep(0.5)
 
def get_input(prompt="  Enter option: "):
    return input(prompt).strip()
 
def add_transaction(user, desc, amount, t_type):
    """Add a new transaction to user history."""
    today = datetime.now().strftime("%d-%b-%Y")
    user["transactions"].insert(0, {
        "date": today,
        "desc": desc,
        "amount": amount,
        "type": t_type
    })
 
 
# ─────────────────────────────────────────────
#   SCREEN: MAIN MENU (not logged in)
# ─────────────────────────────────────────────
 
def show_main_menu():
    print()
    separator("═")
    # print("   ███████╗██╗██████╗ ███████╗████████╗██████╗  █████╗ ███╗  ██╗██╗  ██╗")
    # print("   ██╔════╝██║██╔══██╗██╔════╝╚══██╔══╝██╔══██╗██╔══██╗████╗ ██║██║ ██╔╝")
    # print("   █████╗  ██║██████╔╝███████╗   ██║   ██████╔╝███████║██╔██╗██║█████╔╝ ")
    # print("   ██╔══╝  ██║██╔══██╗╚════██║   ██║   ██╔══██╗██╔══██║██║╚████║██╔═██╗ ")
    # print("   ██║     ██║██║  ██║███████║   ██║   ██████╔╝██║  ██║██║ ╚███║██║  ██╗")
    separator("═")
    print("   Nigeria's Finest Bank Console Banking System")
    print()
    print("  [1] Login to My Account")
    print("  [2] Open New Account")
    print("  [3] Contact & Support")
    print("  [4] FirstBank Products & Rates")
    print("  [5] Branch / ATM Locator")
    print("  [0] Exit")
    separator()
    print()
 
 
# ─────────────────────────────────────────────
#   SCREEN: LOGIN
# ─────────────────────────────────────────────
 
def login():
    header("LOGIN TO YOUR ACCOUNT")
    account_number = get_input("  Enter Account Number: ")
 
    if account_number in users:
        user = users[account_number]
        attempts = 0
        max_attempts = 3
 
        while attempts < max_attempts:
            pin = get_input("  Enter PIN: ")
 
            if pin == user["pin"]:
                print()
                print(f"  ✓ Login successful! Welcome, {user['name']}.")
                pause()
                return user, account_number
            else:
                attempts += 1
                remaining = max_attempts - attempts
                if remaining > 0:
                    print(f"  ✗ Incorrect PIN. {remaining} attempt(s) remaining.")
                else:
                    print("  ✗ Account temporarily locked. Please visit a branch.")
    else:
        print("  ✗ Account number not found. Please check and try again.")
 
    return None, None
 
 
# ─────────────────────────────────────────────
#   SCREEN: DASHBOARD MENU (logged in)
# ─────────────────────────────────────────────
 
def show_dashboard(user):
    print()
    separator("═")
    print(f"  Welcome, {user['name']}")
    print(f"  Account Type: {user['account_type']}  |  {datetime.now().strftime('%d %b %Y, %H:%M')}")
    separator("═")
    print()
    print("   MAIN MENU ")
    print()
    print("  [1]  Account Overview & Balance")
    print("  [2]  Fund Transfer")
    print("  [3]  Transaction History")
    print("  [4]  Bill Payments")
    print("  [5]  Airtime & Data Purchase")
    print("  [6]  Loans & Credit")
    print("  [7]  Savings & Investments")
    print("  [8]  Card Services")
    print("  [9]  Change PIN")
    print("  [10] Account Settings")
    print("  [11] Cheque Services")
    print("  [12] Foreign Exchange")
    print("  [13] Statements & Reports")
    print("  [14] Notifications & Alerts")
    print("  [0]  Logout")
    print()
    separator()
 
 
# ─────────────────────────────────────────────
#   OPTION 1 — ACCOUNT OVERVIEW
# ─────────────────────────────────────────────
 
def account_overview(user, account_number):
    header("ACCOUNT OVERVIEW")
    print(f"  Name            : {user['name']}")
    print(f"  Account Number  : {account_number}")
    print(f"  BVN             : {user['bvn']}")
    print(f"  Account Type    : {user['account_type']}")
    print(f"  Phone           : {user['phone']}")
    print(f"  Status          : ● Active")
    separator("─")
    print(f"  Ledger Balance      : {fmt(user['balance'])}")
    print(f"  Available Balance   : {fmt(user['balance'] - 5000)}")
    print(f"  Savings Balance     : {fmt(user['savings_balance'])}")
    print(f"  Loan Outstanding    : {fmt(user['loan_balance'])}")
    separator("═")
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 2 — FUND TRANSFER
# ─────────────────────────────────────────────
 
def fund_transfer(user):
    header("FUND TRANSFER")
    print("  [1] Transfer to FirstBank Account")
    print("  [2] Transfer to Other Bank (NIP/NIBSS)")
    print("  [3] Scheduled Transfer")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    if choice == "1":
        bank_label = "FirstBank"
        fee = 0
    elif choice == "2":
        bank_label = "Other Bank (NIP)"
        fee = 50
    elif choice == "3":
        print("  ✓ Scheduled Transfer — Feature coming soon.")
        return
    elif choice == "0":
        return
    else:
        print("  ✗ Invalid option.")
        return
 
    recipient = get_input("  Enter recipient account number: ")
    if len(recipient) != 10 or not recipient.isdigit():
        print("  ✗ Invalid account number. Must be 10 digits.")
        return
 
    # Simulate account name lookup
    print(f"  Fetching account details...")
    pause()
    recipient_name = "CHIDI OKAFOR"  # mock lookup
    print(f"  Account Name    : {recipient_name}")
    print(f"  Bank            : {bank_label}")
 
    try:
        amount = float(get_input("  Enter amount (₦): "))
    except ValueError:
        print("  ✗ Invalid amount entered.")
        return
 
    if amount <= 0:
        print("  ✗ Amount must be greater than zero.")
    elif amount > user["balance"]:
        print(f"  ✗ Insufficient funds. Available: {fmt(user['balance'])}")
    else:
        total = amount + fee
        print()
        separator("─")
        print(f"  Transfer Summary:")
        print(f"  To         : {recipient_name} ({recipient})")
        print(f"  Bank       : {bank_label}")
        print(f"  Amount     : {fmt(amount)}")
        print(f"  Fee        : {fmt(fee)}")
        print(f"  Total      : {fmt(total)}")
        separator("─")
        confirm = get_input("  Confirm transfer? [yes/no]: ").lower()
 
        if confirm == "yes":
            pin = get_input("  Enter PIN to authorize: ")
            if pin == user["pin"]:
                user["balance"] -= total
                add_transaction(user, f"Transfer to {recipient_name}", -amount, "debit")
                ref = generate_ref()
                print()
                print(f"  ✓ Transfer of {fmt(amount)} to {recipient_name} successful!")
                print(f"  Reference   : {ref}")
                print(f"  New Balance : {fmt(user['balance'])}")
            else:
                print("  ✗ Incorrect PIN. Transfer cancelled.")
        else:
            print("  Transfer cancelled.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 3 — TRANSACTION HISTORY
# ─────────────────────────────────────────────
 
def transaction_history(user):
    header("TRANSACTION HISTORY — Last 10")
    print(f"  {'DATE':<14} {'DESCRIPTION':<34} {'AMOUNT':>14}")
    separator("─")
 
    for t in user["transactions"][:10]:
        sign = "+" if t["type"] == "credit" else "-"
        desc = t["desc"][:33]
        print(f"  {t['date']:<14} {desc:<34} {sign}{fmt(t['amount']):>14}")
 
    separator("═")
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 4 — BILL PAYMENTS
# ─────────────────────────────────────────────
 
def bill_payments(user):
    header("BILL PAYMENTS")
    print("  [1] Electricity (DISCO)")
    print("  [2] DSTV / GOtv / Startimes")
    print("  [3] Water Bill")
    print("  [4] LAWMA (Waste)")
    print("  [5] Internet (ISP)")
    print("  [6] School Fees / Remita")
    print("  [7] NTA / Government Levies")
    print("  [8] Insurance Premiums")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    bill_types = {
        "1": "Electricity (DISCO)",
        "2": "DSTV/GOtv/Startimes",
        "3": "Water Bill",
        "4": "LAWMA",
        "5": "Internet (ISP)",
        "6": "School Fees / Remita",
        "7": "NTA / Government Levies",
        "8": "Insurance Premiums"
    }
 
    if choice == "0":
        return
    elif choice in bill_types:
        bill_name = bill_types[choice]
        meter_ref = get_input(f"  Enter {bill_name} meter/reference number: ")
        try:
            amount = float(get_input("  Enter amount (₦): "))
        except ValueError:
            print("  ✗ Invalid amount.")
            return
 
        if amount <= 0:
            print("  ✗ Amount must be greater than zero.")
        elif amount > user["balance"]:
            print(f"  ✗ Insufficient funds. Available: {fmt(user['balance'])}")
        else:
            print()
            separator("─")
            print(f"  Bill Payment Summary:")
            print(f"  Bill Type   : {bill_name}")
            print(f"  Reference   : {meter_ref}")
            print(f"  Amount      : {fmt(amount)}")
            separator("─")
            confirm = get_input("  Confirm payment? [yes/no]: ").lower()
 
            if confirm == "yes":
                pin = get_input("  Enter PIN to authorize: ")
                if pin == user["pin"]:
                    user["balance"] -= amount
                    add_transaction(user, f"Bill Payment - {bill_name}", -amount, "debit")
                    ref = generate_ref()
                    print()
                    print(f"  ✓ {bill_name} payment of {fmt(amount)} successful!")
                    print(f"  Reference   : {ref}")
                    print(f"  New Balance : {fmt(user['balance'])}")
                else:
                    print("  ✗ Incorrect PIN. Payment cancelled.")
            else:
                print("  Payment cancelled.")
    else:
        print("  ✗ Invalid option.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 5 — AIRTIME & DATA PURCHASE
# ─────────────────────────────────────────────
 
DATA_BUNDLES = {
    "MTN": [
        {"plan": "1GB — 1 Day",    "price": 300},
        {"plan": "2GB — 2 Days",   "price": 500},
        {"plan": "5GB — 7 Days",   "price": 1500},
        {"plan": "10GB — 30 Days", "price": 3000},
        {"plan": "20GB — 30 Days", "price": 5000},
    ],
    "Glo": [
        {"plan": "1.5GB — 1 Day",  "price": 300},
        {"plan": "3GB — 2 Days",   "price": 500},
        {"plan": "7GB — 7 Days",   "price": 1500},
        {"plan": "15GB — 30 Days", "price": 3000},
        {"plan": "30GB — 30 Days", "price": 5000},
    ],
    "Airtel": [
        {"plan": "1GB — 1 Day",    "price": 300},
        {"plan": "2GB — 3 Days",   "price": 500},
        {"plan": "6GB — 7 Days",   "price": 1500},
        {"plan": "12GB — 30 Days", "price": 3000},
        {"plan": "25GB — 30 Days", "price": 5000},
    ],
    "9mobile": [
        {"plan": "500MB — 1 Day",  "price": 200},
        {"plan": "1.5GB — 3 Days", "price": 500},
        {"plan": "4GB — 7 Days",   "price": 1500},
        {"plan": "11GB — 30 Days", "price": 3000},
        {"plan": "22GB — 30 Days", "price": 5000},
    ],
}
 
def airtime_and_data(user):
    header("AIRTIME & DATA PURCHASE")
    print("  [1] Buy Airtime — MTN")
    print("  [2] Buy Airtime — Glo")
    print("  [3] Buy Airtime — Airtel")
    print("  [4] Buy Airtime — 9mobile")
    print("  [5] Buy Data Bundle — MTN")
    print("  [6] Buy Data Bundle — Glo")
    print("  [7] Buy Data Bundle — Airtel")
    print("  [8] Buy Data Bundle — 9mobile")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    network_map = {
        "1": ("MTN",    "airtime"),
        "2": ("Glo",    "airtime"),
        "3": ("Airtel", "airtime"),
        "4": ("9mobile","airtime"),
        "5": ("MTN",    "data"),
        "6": ("Glo",    "data"),
        "7": ("Airtel", "data"),
        "8": ("9mobile","data"),
    }
 
    if choice == "0":
        return
    elif choice in network_map:
        network, purchase_type = network_map[choice]
 
        phone = get_input(f"  Enter {network} phone number: ")
        if len(phone) < 10 or not phone.replace("+", "").isdigit():
            print("  ✗ Invalid phone number.")
            get_input("  Press Enter to go back...")
            return
 
        if purchase_type == "airtime":
            buy_airtime(user, network, phone)
        else:
            buy_data(user, network, phone)
    else:
        print("  ✗ Invalid option.")
        get_input("  Press Enter to go back...")
 
 
def buy_airtime(user, network, phone):
    try:
        amount = float(get_input(f"  Enter airtime amount (₦50 – ₦50,000): "))
    except ValueError:
        print("  ✗ Invalid amount.")
        get_input("  Press Enter to go back...")
        return
 
    if amount < 50:
        print("  ✗ Minimum airtime is ₦50.")
    elif amount > 50000:
        print("  ✗ Maximum airtime per transaction is ₦50,000.")
    elif amount > user["balance"]:
        print(f"  ✗ Insufficient funds. Available: {fmt(user['balance'])}")
    else:
        separator("─")
        print(f"  Network     : {network}")
        print(f"  Phone       : {phone}")
        print(f"  Amount      : {fmt(amount)}")
        separator("─")
        confirm = get_input("  Confirm purchase? [yes/no]: ").lower()
 
        if confirm == "yes":
            pin = get_input("  Enter PIN to authorize: ")
            if pin == user["pin"]:
                user["balance"] -= amount
                add_transaction(user, f"{network} Airtime - {phone}", -amount, "debit")
                ref = generate_ref()
                print()
                print(f"  ✓ {fmt(amount)} {network} airtime sent to {phone}!")
                print(f"  Reference   : {ref}")
                print(f"  New Balance : {fmt(user['balance'])}")
            else:
                print("  ✗ Incorrect PIN. Purchase cancelled.")
        else:
            print("  Purchase cancelled.")
 
    get_input("  Press Enter to go back...")
 
 
def buy_data(user, network, phone):
    bundles = DATA_BUNDLES[network]
 
    print()
    print(f"  Available {network} Data Bundles:")
    separator("─")
    for i, b in enumerate(bundles, 1):
        print(f"  [{i}] {b['plan']:<22} — {fmt(b['price'])}")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    if choice == "0":
        return
 
    try:
        idx = int(choice) - 1
        if idx < 0 or idx >= len(bundles):
            raise ValueError
    except ValueError:
        print("  ✗ Invalid bundle selection.")
        get_input("  Press Enter to go back...")
        return
 
    selected = bundles[idx]
    price = selected["price"]
 
    if price > user["balance"]:
        print(f"  ✗ Insufficient funds. Available: {fmt(user['balance'])}")
    else:
        separator("─")
        print(f"  Network     : {network}")
        print(f"  Phone       : {phone}")
        print(f"  Bundle      : {selected['plan']}")
        print(f"  Amount      : {fmt(price)}")
        separator("─")
        confirm = get_input("  Confirm purchase? [yes/no]: ").lower()
 
        if confirm == "yes":
            pin = get_input("  Enter PIN to authorize: ")
            if pin == user["pin"]:
                user["balance"] -= price
                add_transaction(user, f"{network} Data {selected['plan']} - {phone}", -price, "debit")
                ref = generate_ref()
                print()
                print(f"  ✓ {network} {selected['plan']} data activated on {phone}!")
                print(f"  Reference   : {ref}")
                print(f"  New Balance : {fmt(user['balance'])}")
            else:
                print("  ✗ Incorrect PIN. Purchase cancelled.")
        else:
            print("  Purchase cancelled.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 6 — LOANS & CREDIT
# ─────────────────────────────────────────────
 
def loans_and_credit(user):
    header("LOANS & CREDIT SERVICES")
    print("  ● FirstAdvance     — Instant salary advance, 2% monthly")
    print("  ● FirstCredit      — Personal loan up to ₦5M")
    print("  ● SME Loan         — Business financing up to ₦50M")
    print("  ● Mortgage (FBN)   — Home ownership, up to 20 years")
    print("  ● Auto Loan        — Vehicle financing, 18 months")
    separator("─")
    print(f"  Loan Outstanding  : {fmt(user['loan_balance'])}")
    print(f"  Next Repayment    : ₦8,333.33 on 01-Jun-2026")
    separator("─")
    print("  [1] Apply for New Loan")
    print("  [2] Repay Loan")
    print("  [3] Loan Statement")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    if choice == "1":
        print()
        print("  Select Loan Type:")
        print("  [1] FirstAdvance (Salary Advance)")
        print("  [2] FirstCredit  (Personal Loan)")
        print("  [3] SME Loan")
        print("  [0] Back")
        ltype = get_input()
 
        loan_names = {"1": "FirstAdvance", "2": "FirstCredit", "3": "SME Loan"}
 
        if ltype in loan_names:
            try:
                amount = float(get_input(f"  Enter loan amount (₦): "))
            except ValueError:
                print("  ✗ Invalid amount.")
                get_input("  Press Enter to go back...")
                return
 
            if amount <= 0:
                print("  ✗ Amount must be greater than zero.")
            else:
                print()
                print(f"  ✓ {loan_names[ltype]} application of {fmt(amount)} submitted!")
                print("    Decision within 24 hours. Check back via option [6].")
        elif ltype == "0":
            return
        else:
            print("  ✗ Invalid option.")
 
    elif choice == "2":
        try:
            amount = float(get_input(f"  Enter repayment amount (₦): "))
        except ValueError:
            print("  ✗ Invalid amount.")
            get_input("  Press Enter to go back...")
            return
 
        if amount <= 0:
            print("  ✗ Amount must be greater than zero.")
        elif amount > user["balance"]:
            print(f"  ✗ Insufficient funds. Available: {fmt(user['balance'])}")
        elif amount > user["loan_balance"]:
            print(f"  ✗ Amount exceeds loan balance of {fmt(user['loan_balance'])}.")
        else:
            pin = get_input("  Enter PIN to authorize: ")
            if pin == user["pin"]:
                user["balance"] -= amount
                user["loan_balance"] -= amount
                add_transaction(user, "Loan Repayment", -amount, "debit")
                print(f"  ✓ Loan repayment of {fmt(amount)} successful!")
                print(f"  Remaining Loan Balance : {fmt(user['loan_balance'])}")
            else:
                print("  ✗ Incorrect PIN.")
 
    elif choice == "3":
        print()
        print(f"  Loan Balance     : {fmt(user['loan_balance'])}")
        print(f"  Interest Rate    : 2% monthly")
        print(f"  Monthly Payment  : ₦8,333.33")
        print(f"  Next Due Date    : 01-Jun-2026")
 
    elif choice == "0":
        return
    else:
        print("  ✗ Invalid option.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 7 — SAVINGS & INVESTMENTS
# ─────────────────────────────────────────────
 
def savings_and_investments(user):
    header("SAVINGS & INVESTMENTS")
    print("  ● FirstSave       — Regular savings, 4.5% p.a")
    print("  ● Target Savings  — Goal-based savings plan")
    print("  ● Fixed Deposit   — 30–365 days, up to 14% p.a")
    print("  ● FBN Treasury    — Government bonds & T-bills")
    print("  ● FBN Mutual Fund — Diversified portfolio")
    print("  ● Dollar Savings  — USD-denominated account")
    separator("─")
    print(f"  Savings Balance   : {fmt(user['savings_balance'])}")
    separator("─")
    print("  [1] Top Up Savings")
    print("  [2] Open Fixed Deposit")
    print("  [3] Liquidate Savings")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    if choice == "1":
        try:
            amount = float(get_input("  Enter amount to save (₦): "))
        except ValueError:
            print("  ✗ Invalid amount.")
            get_input("  Press Enter to go back...")
            return
 
        if amount <= 0:
            print("  ✗ Amount must be greater than zero.")
        elif amount > user["balance"]:
            print(f"  ✗ Insufficient funds. Available: {fmt(user['balance'])}")
        else:
            pin = get_input("  Enter PIN: ")
            if pin == user["pin"]:
                user["balance"] -= amount
                user["savings_balance"] += amount
                add_transaction(user, "Savings Top-Up", -amount, "debit")
                print(f"  ✓ {fmt(amount)} moved to savings!")
                print(f"  New Savings Balance : {fmt(user['savings_balance'])}")
            else:
                print("  ✗ Incorrect PIN.")
 
    elif choice == "2":
        try:
            amount = float(get_input("  Enter fixed deposit amount (min ₦50,000): "))
        except ValueError:
            print("  ✗ Invalid amount.")
            get_input("  Press Enter to go back...")
            return
 
        if amount < 50000:
            print("  ✗ Minimum fixed deposit is ₦50,000.")
        elif amount > user["balance"]:
            print(f"  ✗ Insufficient funds. Available: {fmt(user['balance'])}")
        else:
            print("  Tenor: [1] 30 days  [2] 90 days  [3] 180 days  [4] 365 days")
            tenor = get_input("  Select tenor: ")
            tenors = {"1": (30, 10), "2": (90, 11), "3": (180, 13), "4": (365, 14)}
            if tenor in tenors:
                days, rate = tenors[tenor]
                interest = amount * (rate / 100) * (days / 365)
                pin = get_input("  Enter PIN: ")
                if pin == user["pin"]:
                    user["balance"] -= amount
                    add_transaction(user, f"Fixed Deposit {days} days", -amount, "debit")
                    print(f"  ✓ Fixed Deposit of {fmt(amount)} for {days} days at {rate}% p.a created!")
                    print(f"  Expected Return : {fmt(amount + interest)}")
                else:
                    print("  ✗ Incorrect PIN.")
            else:
                print("  ✗ Invalid tenor.")
 
    elif choice == "3":
        try:
            amount = float(get_input(f"  Enter amount to withdraw from savings (max {fmt(user['savings_balance'])}): "))
        except ValueError:
            print("  ✗ Invalid amount.")
            get_input("  Press Enter to go back...")
            return
 
        if amount <= 0:
            print("  ✗ Amount must be greater than zero.")
        elif amount > user["savings_balance"]:
            print(f"  ✗ Insufficient savings balance.")
        else:
            pin = get_input("  Enter PIN: ")
            if pin == user["pin"]:
                user["savings_balance"] -= amount
                user["balance"] += amount
                add_transaction(user, "Savings Withdrawal", amount, "credit")
                print(f"  ✓ {fmt(amount)} withdrawn from savings to current account!")
            else:
                print("  ✗ Incorrect PIN.")
 
    elif choice == "0":
        return
    else:
        print("  ✗ Invalid option.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 8 — CARD SERVICES
# ─────────────────────────────────────────────
 
def card_services(user):
    header("CARD SERVICES")
    print("  [1] View Card Details")
    print("  [2] Block / Freeze Card")
    print("  [3] Unblock Card")
    print("  [4] Request New Card")
    print("  [5] Increase Card Limit")
    print("  [6] Enable International Transactions")
    print("  [7] Report Lost / Stolen Card")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    if choice == "1":
        print()
        print(f"  Card Number  : {user['card_number']}")
        print(f"  Expiry       : 08/28")
        print(f"  Type         : Verve Debit")
        print(f"  Status       : {'● Active' if user['card_status'] == 'active' else '● Blocked'}")
 
    elif choice == "2":
        if user["card_status"] == "blocked":
            print("  Card is already blocked.")
        else:
            pin = get_input("  Enter PIN to confirm: ")
            if pin == user["pin"]:
                user["card_status"] = "blocked"
                print("  ✓ Card blocked successfully. Contact us to unblock.")
            else:
                print("  ✗ Incorrect PIN.")
 
    elif choice == "3":
        if user["card_status"] == "active":
            print("  Card is already active.")
        else:
            pin = get_input("  Enter PIN to confirm: ")
            if pin == user["pin"]:
                user["card_status"] = "active"
                print("  ✓ Card unblocked successfully.")
            else:
                print("  ✗ Incorrect PIN.")
 
    elif choice == "4":
        print("  ✓ New card request submitted. Delivery in 5 working days.")
 
    elif choice == "5":
        try:
            new_limit = float(get_input("  Enter new daily limit (₦): "))
        except ValueError:
            print("  ✗ Invalid amount.")
            get_input("  Press Enter to go back...")
            return
        if new_limit > 1000000:
            print("  ✗ Maximum daily limit is ₦1,000,000.")
        else:
            print(f"  ✓ Card limit increase to {fmt(new_limit)} submitted for review.")
 
    elif choice == "6":
        pin = get_input("  Enter PIN to enable international transactions: ")
        if pin == user["pin"]:
            print("  ✓ International transactions enabled on your card.")
        else:
            print("  ✗ Incorrect PIN.")
 
    elif choice == "7":
        pin = get_input("  Enter PIN to confirm card report: ")
        if pin == user["pin"]:
            user["card_status"] = "blocked"
            print("  ✓ Card reported lost/stolen and blocked. A replacement will be issued.")
        else:
            print("  ✗ Incorrect PIN.")
 
    elif choice == "0":
        return
    else:
        print("  ✗ Invalid option.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 9 — CHANGE PIN
# ─────────────────────────────────────────────
 
def change_pin(user):
    header("CHANGE PIN")
 
    old_pin = get_input("  Enter current PIN: ")
    if old_pin != user["pin"]:
        print("  ✗ Incorrect current PIN.")
        get_input("  Press Enter to go back...")
        return
 
    new_pin = get_input("  Enter new 4-digit PIN: ")
    if not new_pin.isdigit() or len(new_pin) != 4:
        print("  ✗ PIN must be exactly 4 digits.")
        get_input("  Press Enter to go back...")
        return
 
    confirm_pin = get_input("  Confirm new PIN: ")
    if new_pin != confirm_pin:
        print("  ✗ PINs do not match. Try again.")
    else:
        user["pin"] = new_pin
        print("  ✓ PIN changed successfully!")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 10 — ACCOUNT SETTINGS
# ─────────────────────────────────────────────
 
def account_settings(user):
    header("ACCOUNT SETTINGS")
    print("  [1] Update Phone Number")
    print("  [2] Update Email Address")
    print("  [3] Update Next of Kin")
    print("  [4] View BVN")
    print("  [5] Enable / Disable USSD")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    if choice == "1":
        new_phone = get_input("  Enter new phone number: ")
        if len(new_phone) >= 10:
            user["phone"] = new_phone
            print(f"  ✓ Phone number updated to {new_phone}.")
        else:
            print("  ✗ Invalid phone number.")
 
    elif choice == "2":
        new_email = get_input("  Enter new email address: ")
        if "@" in new_email:
            user["email"] = new_email
            print(f"  ✓ Email updated to {new_email}.")
        else:
            print("  ✗ Invalid email address.")
 
    elif choice == "3":
        kin_name = get_input("  Enter next of kin name: ")
        kin_phone = get_input("  Enter next of kin phone: ")
        print(f"  ✓ Next of kin updated: {kin_name}, {kin_phone}")
 
    elif choice == "4":
        pin = get_input("  Enter PIN to view BVN: ")
        if pin == user["pin"]:
            print(f"  BVN : {user['bvn']}")
        else:
            print("  ✗ Incorrect PIN.")
 
    elif choice == "5":
        print("  USSD (*894#) is currently ENABLED.")
        toggle = get_input("  Disable USSD? [yes/no]: ").lower()
        if toggle == "yes":
            print("  ✓ USSD banking disabled.")
        else:
            print("  No changes made.")
 
    elif choice == "0":
        return
    else:
        print("  ✗ Invalid option.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 11 — CHEQUE SERVICES
# ─────────────────────────────────────────────
 
def cheque_services(user):
    header("CHEQUE SERVICES")
    print("  [1] Request Cheque Book")
    print("  [2] Stop Cheque")
    print("  [3] Confirm Cheque Status")
    print("  [4] View Issued Cheques")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    if choice == "1":
        leaves = get_input("  Number of leaves [25/50]: ")
        if leaves in ["25", "50"]:
            print(f"  ✓ {leaves}-leaf cheque book requested. Ready in 5 working days.")
        else:
            print("  ✗ Invalid selection.")
 
    elif choice == "2":
        cheque_no = get_input("  Enter cheque number to stop: ")
        pin = get_input("  Enter PIN to authorize: ")
        if pin == user["pin"]:
            print(f"  ✓ Cheque {cheque_no} has been stopped.")
        else:
            print("  ✗ Incorrect PIN.")
 
    elif choice == "3":
        cheque_no = get_input("  Enter cheque number: ")
        print(f"  Cheque {cheque_no} — Status: Issued / Not yet presented")
 
    elif choice == "4":
        print("  No issued cheques on record.")
 
    elif choice == "0":
        return
    else:
        print("  ✗ Invalid option.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 12 — FOREIGN EXCHANGE
# ─────────────────────────────────────────────
 
def foreign_exchange(user):
    header("FOREIGN EXCHANGE")
    rates = {
        "USD": {"buy": 1595.00, "sell": 1600.50},
        "GBP": {"buy": 2010.00, "sell": 2020.00},
        "EUR": {"buy": 1720.00, "sell": 1730.00},
        "CNY": {"buy":  219.00, "sell":  222.00},
    }
    print("  Today's Indicative Rates:")
    separator("─")
    for currency, r in rates.items():
        print(f"  {currency}/NGN   Buy: {fmt(r['buy'])}   Sell: {fmt(r['sell'])}")
    separator("─")
    print("  [1] Request FX / PTA / BTA")
    print("  [2] Domiciliary Account Transfer")
    print("  [3] Wire Transfer (SWIFT)")
    print("  [0] Back")
    separator()
 
    choice = get_input()
 
    if choice == "1":
        currency = get_input("  Enter currency (USD/GBP/EUR): ").upper()
        if currency in rates:
            try:
                amount = float(get_input(f"  Enter {currency} amount: "))
            except ValueError:
                print("  ✗ Invalid amount.")
                get_input("  Press Enter to go back...")
                return
            naira_equiv = amount * rates[currency]["sell"]
            if naira_equiv > user["balance"]:
                print(f"  ✗ Insufficient funds. Need {fmt(naira_equiv)}")
            else:
                pin = get_input("  Enter PIN to authorize: ")
                if pin == user["pin"]:
                    user["balance"] -= naira_equiv
                    add_transaction(user, f"FX Purchase {amount}{currency}", -naira_equiv, "debit")
                    print(f"  ✓ {amount} {currency} purchased at {fmt(rates[currency]['sell'])}/unit")
                    print(f"  Total Debit     : {fmt(naira_equiv)}")
                    print(f"  New Balance     : {fmt(user['balance'])}")
                else:
                    print("  ✗ Incorrect PIN.")
        else:
            print("  ✗ Currency not supported.")
 
    elif choice in ("2", "3"):
        print("  ✓ Request submitted. Contact your RM or visit a branch to complete.")
 
    elif choice == "0":
        return
    else:
        print("  ✗ Invalid option.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 13 — STATEMENTS
# ─────────────────────────────────────────────
 
def statements(user):
    header("STATEMENTS & REPORTS")
    print("  [1] Current Month Statement")
    print("  [2] 3-Month Statement")
    print("  [3] 6-Month Statement")
    print("  [4] 12-Month Statement")
    print("  [5] Email Statement to Registered Address")
    print("  [6] Tax Certificate")
    print("  [0] Back")
    separator()
 
    choice = get_input()
    periods = {"1": "Current Month", "2": "3 Months", "3": "6 Months", "4": "12 Months"}
 
    if choice in periods:
        print(f"  ✓ {periods[choice]} statement generated.")
        print(f"  Sent to     : {user['email']}")
        print(f"  Reference   : {generate_ref()}")
    elif choice == "5":
        print(f"  ✓ Statement emailed to {user['email']}")
    elif choice == "6":
        print(f"  ✓ Tax certificate for 2025 generated and sent to {user['email']}")
    elif choice == "0":
        return
    else:
        print("  ✗ Invalid option.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   OPTION 14 — NOTIFICATIONS
# ─────────────────────────────────────────────
 
alerts = {
    "1": {"name": "Debit Alert (SMS/Email)",   "state": True},
    "2": {"name": "Credit Alert (SMS/Email)",   "state": True},
    "3": {"name": "Low Balance Alert",          "state": False},
    "4": {"name": "Loan Due Reminder",          "state": True},
    "5": {"name": "Transaction Summary",        "state": False},
}
 
def notifications():
    header("NOTIFICATIONS & ALERTS")
    for key, alert in alerts.items():
        status = "ON " if alert["state"] else "OFF"
        print(f"  [{key}] {alert['name']:<35} [{status}]")
    print("  [0] Back")
    separator()
    print("  Select number to toggle:")
 
    choice = get_input()
 
    if choice == "0":
        return
    elif choice in alerts:
        alerts[choice]["state"] = not alerts[choice]["state"]
        new_state = "ON" if alerts[choice]["state"] else "OFF"
        print(f"  ✓ {alerts[choice]['name']} turned {new_state}.")
    else:
        print("  ✗ Invalid option.")
 
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   NON-LOGIN OPTIONS
# ─────────────────────────────────────────────
 
def open_new_account():
    header("OPEN NEW ACCOUNT")
    print("  You can open a FirstBank account in 3 ways:")
    print()
    print("  1. Visit any FirstBank Branch")
    print("     Bring: BVN, Valid ID, Passport Photograph,")
    print("     Utility Bill (not older than 3 months)")
    print()
    print("  2. FirstMobile App")
    print("     Download on iOS or Android and self-onboard")
    print()
    print("  3. USSD — Dial *894#")
    print("     Account opened instantly using your BVN")
    separator()
    get_input("  Press Enter to go back...")
 
def contact_support():
    header("CONTACT & SUPPORT")
    print("  Customer Care   : 0700 FIRST BANK (34778 2265)")
    print("  WhatsApp        : +234 700 34778 2265")
    print("  Email           : info@firstbanknigeria.com")
    print("  Head Office     : 35 Marina, Lagos Island, Lagos")
    print("  USSD Code       : *894#")
    print("  Website         : www.firstbanknigeria.com")
    separator("─")
    print("  Available 24/7 | Report fraud: 0800 FRAUDSTOP")
    separator()
    get_input("  Press Enter to go back...")
 
def products_and_rates():
    header("FIRSTBANK PRODUCTS & RATES")
    print("  ACCOUNTS")
    print("  ● FirstCurrent Plus   — Zero COT, debit card, internet banking")
    print("  ● FirstSave           — 4.5% p.a, no minimum balance")
    print("  ● FirstDiamond        — Premium, dedicated Relationship Manager")
    print("  ● Kiddies/Teen Acct   — 5% p.a, parental controls")
    print("  ● Domiciliary Account — USD / GBP / EUR")
    separator("─")
    print("  LOANS")
    print("  ● FirstAdvance        — Instant salary advance, 2% monthly")
    print("  ● FirstCredit         — Up to ₦5M, 24 months tenure")
    print("  ● SME Loan            — Up to ₦50M, collateral-backed")
    print("  ● Mortgage            — Up to 20 years, 14% p.a")
    separator("─")
    print("  INVESTMENTS")
    print("  ● Fixed Deposit       — 30–365 days, up to 14% p.a")
    print("  ● FBN Treasury Bills  — Government-backed, risk-free")
    print("  ● FBN Mutual Funds    — Balanced & equity funds")
    separator()
    get_input("  Press Enter to go back...")
 
def branch_locator():
    header("BRANCH / ATM LOCATOR")
    print("  Nearest Branches — Kano State:")
    separator("─")
    print("  [1] Kano Main Branch        — Bank Road, Kano")
    print("  [2] Bompai Branch           — Bompai Road, Kano")
    print("  [3] Kasuwar Kurmi Branch    — Old City, Kano")
    print("  [4] Airport Road Agency     — Mallam Aminu Int'l Airport")
    separator("─")
    print("  Total Branches: 750+ nationwide | ATMs: 2,100+")
    separator()
    get_input("  Press Enter to go back...")
 
 
# ─────────────────────────────────────────────
#   MAIN APP LOOP
# ─────────────────────────────────────────────
 
def main():
    while True:
        show_main_menu()
        choice = get_input("  Enter option: ")
 
        if choice == "1":
            user, account_number = login()
 
            if user is not None:
                # ── LOGGED-IN LOOP ──
                while True:
                    show_dashboard(user)
                    dash_choice = get_input("  Enter option: ")
 
                    if dash_choice == "1":
                        account_overview(user, account_number)
                    elif dash_choice == "2":
                        fund_transfer(user)
                    elif dash_choice == "3":
                        transaction_history(user)
                    elif dash_choice == "4":
                        bill_payments(user)
                    elif dash_choice == "5":
                        airtime_and_data(user)
                    elif dash_choice == "6":
                        loans_and_credit(user)
                    elif dash_choice == "7":
                        savings_and_investments(user)
                    elif dash_choice == "8":
                        card_services(user)
                    elif dash_choice == "9":
                        change_pin(user)
                    elif dash_choice == "10":
                        account_settings(user)
                    elif dash_choice == "11":
                        cheque_services(user)
                    elif dash_choice == "12":
                        foreign_exchange(user)
                    elif dash_choice == "13":
                        statements(user)
                    elif dash_choice == "14":
                        notifications()
                    elif dash_choice == "0":
                        print()
                        print("  Session ended. Logged out safely. Goodbye!")
                        print()
                        break
                    else:
                        print("  ✗ Invalid option. Please try again.")
 
        elif choice == "2":
            open_new_account()
        elif choice == "3":
            contact_support()
        elif choice == "4":
            products_and_rates()
        elif choice == "5":
            branch_locator()
        elif choice == "0":
            print()
            print("  Thank you for banking with FirstBank Nigeria.")
            print("  Goodbye!")
            print()
            break
        else:
            print("  ✗ Invalid option. Please try again.")
 
 
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
 
