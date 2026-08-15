import sqlite3


# ==========================================
# BANK ACCOUNT CLASS
# ==========================================

class BankAccount:

    def __init__(self, account_number, name, pin, balance):
        self.account_number = account_number
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def show_details(self):

        print("\n Account Details - v3_sqlite.py:19")
        print("Account Number: - v3_sqlite.py:20", self.account_number)
        print("Name: - v3_sqlite.py:21", self.name)
        print("Balance: ₹ - v3_sqlite.py:22", self.balance)

    def login(self, entered_pin):

        if entered_pin == self.pin:
            return True
        else:
            return False

    def deposit(self, amount):

        if amount <= 0:
            print("Invalid deposit amount! - v3_sqlite.py:34")
            return False

        self.balance = self.balance + amount

        self.transactions.append(
            "Deposited ₹" + str(amount)
        )

        print("₹ - v3_sqlite.py:43", amount, "deposited successfully!")
        print("New balance: ₹ - v3_sqlite.py:44", self.balance)

        return True

    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount! - v3_sqlite.py:51")
            return False

        if amount > self.balance:
            print("Insufficient balance! - v3_sqlite.py:55")
            return False

        self.balance = self.balance - amount

        self.transactions.append(
            "Withdrawn ₹" + str(amount)
        )

        print("₹ - v3_sqlite.py:64", amount, "withdrawn successfully!")
        print("New balance: ₹ - v3_sqlite.py:65", self.balance)

        return True

    def show_transactions(self):

        print("\n Transaction History - v3_sqlite.py:71")

        if len(self.transactions) == 0:

            print("No transactions yet. - v3_sqlite.py:75")

            return

        for transaction in self.transactions:

            print(transaction)


# ==========================================
# BANK CLASS
# ==========================================

class Bank:

    def __init__(self):

        self.connection = sqlite3.connect("bank.db")

        self.cursor = self.connection.cursor()

        self.create_table()

    # ======================================
    # CREATE DATABASE TABLE
    # ======================================

    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            account_number INTEGER PRIMARY KEY,
            name TEXT,
            pin TEXT,
            balance REAL
        )
        """)

        self.connection.commit()

    # ======================================
    # CREATE ACCOUNT
    # ======================================

    def create_account(self, name, pin, balance):

        self.cursor.execute(
            "SELECT MAX(account_number) FROM accounts"
        )

        result = self.cursor.fetchone()

        if result[0] is None:

            account_number = 1001

        else:

            account_number = result[0] + 1

        self.cursor.execute(
            """
            INSERT INTO accounts
            (account_number, name, pin, balance)
            VALUES (?, ?, ?, ?)
            """,
            (
                account_number,
                name,
                pin,
                balance
            )
        )

        self.connection.commit()

        account = BankAccount(
            account_number,
            name,
            pin,
            balance
        )

        return account

    # ======================================
    # FIND ACCOUNT
    # ======================================

    def find_account(self, account_number):

        self.cursor.execute(
            """
            SELECT account_number, name, pin, balance
            FROM accounts
            WHERE account_number = ?
            """,
            (account_number,)
        )

        result = self.cursor.fetchone()

        if result is None:

            return None

        account = BankAccount(
            result[0],
            result[1],
            result[2],
            result[3]
        )

        return account

    # ======================================
    # UPDATE BALANCE
    # ======================================

    def update_balance(self, account):

        self.cursor.execute(
            """
            UPDATE accounts
            SET balance = ?
            WHERE account_number = ?
            """,
            (
                account.balance,
                account.account_number
            )
        )

        self.connection.commit()

    # ======================================
    # UPDATE NAME
    # ======================================

    def update_name(self, account_number, new_name):

        self.cursor.execute(
            """
            UPDATE accounts
            SET name = ?
            WHERE account_number = ?
            """,
            (
                new_name,
                account_number
            )
        )

        self.connection.commit()

    # ======================================
    # CLOSE DATABASE
    # ======================================

    def close(self):

        self.connection.close()


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    bank = Bank()

    while True:

        print("\n================================")
        print("      BANKING MANAGEMENT SYSTEM")
        print("================================")

        print("1. Create Account")
        print("2. Login")
        print("3. Search Account")
        print("4. Exit")

        choice = input("Enter your choice: ")

        # ==================================
        # CREATE ACCOUNT
        # ==================================

        if choice == "1":

            print("\n----- Create Account -----")

            name = input("Enter your name: ")

            pin = input("Create a 4-digit PIN: ")

            if len(pin) != 4 or not pin.isdigit():

                print("PIN must contain exactly 4 digits!")

                continue

            try:

                balance = float(
                    input("Enter opening balance: ")
                )

            except ValueError:

                print("Please enter a valid amount!")

                continue

            if balance < 0:

                print("Balance cannot be negative!")

                continue

            account = bank.create_account(
                name,
                pin,
                balance
            )

            print("\nAccount created successfully!")

            print(
                "Your account number is:",
                account.account_number
            )

        # ==================================
        # LOGIN
        # ==================================

        elif choice == "2":

            print("\n----- Login -----")

            try:

                account_number = int(
                    input("Enter account number: ")
                )

            except ValueError:

                print("Invalid account number!")

                continue

            account = bank.find_account(
                account_number
            )

            if account is None:

                print("Account not found!")

                continue

            pin = input("Enter PIN: ")

            if account.login(pin) == False:

                print("Incorrect PIN!")

                continue

            print("\nLogin successful!")

            print("Welcome,", account.name)

            # ==============================
            # ACCOUNT MENU
            # ==============================

            while True:

                print("\n--------- ACCOUNT MENU ---------")

                print("1. Deposit")
                print("2. Withdraw")
                print("3. Check Balance")
                print("4. Account Details")
                print("5. Transaction History")
                print("6. Logout")

                account_choice = input(
                    "Enter your choice: "
                )

                # --------------------------
                # DEPOSIT
                # --------------------------

                if account_choice == "1":

                    try:

                        amount = float(
                            input("Enter deposit amount: ")
                        )

                    except ValueError:

                        print("Please enter a valid amount!")

                        continue

                    if account.deposit(amount):

                        bank.update_balance(account)

                # --------------------------
                # WITHDRAW
                # --------------------------

                elif account_choice == "2":

                    try:

                        amount = float(
                            input("Enter withdrawal amount: ")
                        )

                    except ValueError:

                        print("Please enter a valid amount!")

                        continue

                    if account.withdraw(amount):

                        bank.update_balance(account)

                # --------------------------
                # CHECK BALANCE
                # --------------------------

                elif account_choice == "3":

                    print(
                        "Current balance: ₹",
                        account.balance
                    )

                # --------------------------
                # ACCOUNT DETAILS
                # --------------------------

                elif account_choice == "4":

                    account.show_details()

                # --------------------------
                # TRANSACTIONS
                # --------------------------

                elif account_choice == "5":

                    account.show_transactions()

                # --------------------------
                # LOGOUT
                # --------------------------

                elif account_choice == "6":

                    print("Logged out successfully!")

                    break

                else:

                    print("Invalid choice!")

        # ==================================
        # SEARCH ACCOUNT
        # ==================================

        elif choice == "3":

            print("\n----- Search Account -----")

            try:

                account_number = int(
                    input("Enter account number: ")
                )

            except ValueError:

                print("Invalid account number!")

                continue

            account = bank.find_account(
                account_number
            )

            if account is None:

                print("Account not found!")

            else:

                print("\nAccount found!")

                print(
                    "Account Number:",
                    account.account_number
                )

                print(
                    "Name:",
                    account.name
                )

                print(
                    "Balance: ₹",
                    account.balance
                )

        # ==================================
        # EXIT
        # ==================================

        elif choice == "4":

            print(
                "\nThank you for using the Banking Management System!"
            )

            print("Goodbye!")

            bank.close()

            break

        else:

            print("Invalid choice!")


# ==========================================
# START PROGRAM
# ==========================================

main()