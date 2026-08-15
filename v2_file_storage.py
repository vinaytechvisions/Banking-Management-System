import json


class BankAccount:

    def __init__(self, account_number, name, pin, balance):
        self.account_number = account_number
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def show_details(self):
        print("\n Account Details - v2_file_storage.py:14")
        print("Account Number: - v2_file_storage.py:15", self.account_number)
        print("Name: - v2_file_storage.py:16", self.name)
        print("Balance: ₹ - v2_file_storage.py:17", self.balance)

    def login(self, entered_pin):
        if entered_pin == self.pin:
            return True
        else:
            return False

    def deposit(self, amount):

        if amount <= 0:
            print("Invalid deposit amount! - v2_file_storage.py:28")
            return

        self.balance = self.balance + amount

        self.transactions.append(
            "Deposited ₹" + str(amount)
        )

        print("₹ - v2_file_storage.py:37", amount, "deposited successfully!")
        print("New balance: ₹ - v2_file_storage.py:38", self.balance)

    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount! - v2_file_storage.py:43")
            return

        if amount > self.balance:
            print("Insufficient balance! - v2_file_storage.py:47")
            return

        self.balance = self.balance - amount

        self.transactions.append(
            "Withdrawn ₹" + str(amount)
        )

        print("₹ - v2_file_storage.py:56", amount, "withdrawn successfully!")
        print("New balance: ₹ - v2_file_storage.py:57", self.balance)

    def show_transactions(self):

        print("\n Transaction History - v2_file_storage.py:61")

        if len(self.transactions) == 0:
            print("No transactions yet. - v2_file_storage.py:64")
            return

        for transaction in self.transactions:
            print(transaction)


class Bank:

    def __init__(self):

        self.accounts = []
        self.next_account_number = 1001

        self.load_data()

    # -----------------------------
    # CREATE ACCOUNT
    # -----------------------------

    def create_account(self, name, pin, balance):

        account = BankAccount(
            self.next_account_number,
            name,
            pin,
            balance
        )

        self.accounts.append(account)

        self.next_account_number = self.next_account_number + 1

        self.save_data()

        return account

    # -----------------------------
    # FIND ACCOUNT
    # -----------------------------

    def find_account(self, account_number):

        for account in self.accounts:

            if account.account_number == account_number:
                return account

        return None

    # -----------------------------
    # SAVE DATA
    # -----------------------------

    def save_data(self):

        data = []

        for account in self.accounts:

            account_data = {
                "account_number": account.account_number,
                "name": account.name,
                "pin": account.pin,
                "balance": account.balance,
                "transactions": account.transactions
            }

            data.append(account_data)

        with open("bank_data.json", "w") as file:

            json.dump(data, file, indent=4)

    # -----------------------------
    # LOAD DATA
    # -----------------------------

    def load_data(self):

        try:

            with open("bank_data.json", "r") as file:

                data = json.load(file)

                for account_data in data:

                    account = BankAccount(
                        account_data["account_number"],
                        account_data["name"],
                        account_data["pin"],
                        account_data["balance"]
                    )

                    account.transactions = account_data["transactions"]

                    self.accounts.append(account)

                # Find the next account number
                if len(self.accounts) > 0:

                    highest_number = max(
                        account.account_number
                        for account in self.accounts
                    )

                    self.next_account_number = highest_number + 1

        except FileNotFoundError:

            # File doesn't exist yet.
            # Start with an empty bank.
            pass


def main():

    bank = Bank()

    while True:

        print("\n================================ - v2_file_storage.py:186")
        print("BANKING MANAGEMENT SYSTEM - v2_file_storage.py:187")
        print("================================ - v2_file_storage.py:188")

        print("1. Create Account - v2_file_storage.py:190")
        print("2. Login - v2_file_storage.py:191")
        print("3. Search Account - v2_file_storage.py:192")
        print("4. Exit - v2_file_storage.py:193")

        choice = input("Enter your choice: ")

        # =================================
        # CREATE ACCOUNT
        # =================================

        if choice == "1":

            print("\n Create Account - v2_file_storage.py:203")

            name = input("Enter your name: ")

            pin = input("Create a 4-digit PIN: ")

            if len(pin) != 4 or not pin.isdigit():

                print("PIN must contain exactly 4 digits! - v2_file_storage.py:211")

                continue

            balance = float(
                input("Enter opening balance: ")
            )

            if balance < 0:

                print("Balance cannot be negative! - v2_file_storage.py:221")

                continue

            account = bank.create_account(
                name,
                pin,
                balance
            )

            print("\nAccount created successfully! - v2_file_storage.py:231")

            print(
                "Your account number is:",
                account.account_number
            )

        # =================================
        # LOGIN
        # =================================

        elif choice == "2":

            print("\n Login - v2_file_storage.py:244")

            account_number = int(
                input("Enter account number: ")
            )

            account = bank.find_account(
                account_number
            )

            if account is None:

                print("Account not found! - v2_file_storage.py:256")

                continue

            pin = input("Enter PIN: ")

            if account.login(pin) == False:

                print("Incorrect PIN! - v2_file_storage.py:264")

                continue

            print("\nLogin successful! - v2_file_storage.py:268")

            print("Welcome, - v2_file_storage.py:270", account.name)

            # =================================
            # ACCOUNT MENU
            # =================================

            while True:

                print("\n ACCOUNT MENU - v2_file_storage.py:278")

                print("1. Deposit - v2_file_storage.py:280")
                print("2. Withdraw - v2_file_storage.py:281")
                print("3. Check Balance - v2_file_storage.py:282")
                print("4. Account Details - v2_file_storage.py:283")
                print("5. Transaction History - v2_file_storage.py:284")
                print("6. Logout - v2_file_storage.py:285")

                account_choice = input(
                    "Enter your choice: "
                )

                # -----------------------------
                # DEPOSIT
                # -----------------------------

                if account_choice == "1":

                    amount = float(
                        input("Enter deposit amount: ")
                    )

                    account.deposit(amount)

                    bank.save_data()

                # -----------------------------
                # WITHDRAW
                # -----------------------------

                elif account_choice == "2":

                    amount = float(
                        input("Enter withdrawal amount: ")
                    )

                    account.withdraw(amount)

                    bank.save_data()

                # -----------------------------
                # BALANCE
                # -----------------------------

                elif account_choice == "3":

                    print(
                        "Current balance: ₹",
                        account.balance
                    )

                # -----------------------------
                # DETAILS
                # -----------------------------

                elif account_choice == "4":

                    account.show_details()

                # -----------------------------
                # TRANSACTIONS
                # -----------------------------

                elif account_choice == "5":

                    account.show_transactions()

                # -----------------------------
                # LOGOUT
                # -----------------------------

                elif account_choice == "6":

                    print("Logged out successfully! - v2_file_storage.py:352")

                    break

                else:

                    print("Invalid choice! - v2_file_storage.py:358")

        # =================================
        # SEARCH ACCOUNT
        # =================================

        elif choice == "3":

            print("\n Search Account - v2_file_storage.py:366")

            account_number = int(
                input("Enter account number: ")
            )

            account = bank.find_account(
                account_number
            )

            if account is None:

                print("Account not found! - v2_file_storage.py:378")

            else:

                print("\nAccount found! - v2_file_storage.py:382")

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

        # =================================
        # EXIT
        # =================================

        elif choice == "4":

            print(
                "\nThank you for using the Banking Management System!"
            )

            print("Goodbye! - v2_file_storage.py:409")

            break

        else:

            print("Invalid choice! - v2_file_storage.py:415")


main()