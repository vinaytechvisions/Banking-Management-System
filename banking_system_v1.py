class BankAccount:

    def __init__(self, account_number, name, pin, balance):
        self.account_number = account_number
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def show_details(self):
        print("\n Account Details - banking_system_v1.py:11")
        print("Account Number: - banking_system_v1.py:12", self.account_number)
        print("Name: - banking_system_v1.py:13", self.name)
        print("Balance: ₹ - banking_system_v1.py:14", self.balance)

    def login(self, entered_pin):
        if entered_pin == self.pin:
            return True
        else:
            return False

    def deposit(self, amount):

        if amount <= 0:
            print("Invalid deposit amount! - banking_system_v1.py:25")
            return

        self.balance = self.balance + amount

        self.transactions.append(
            "Deposited ₹" + str(amount)
        )

        print("₹ - banking_system_v1.py:34", amount, "deposited successfully!")
        print("New balance: ₹ - banking_system_v1.py:35", self.balance)

    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount! - banking_system_v1.py:40")
            return

        if amount > self.balance:
            print("Insufficient balance! - banking_system_v1.py:44")
            return

        self.balance = self.balance - amount

        self.transactions.append(
            "Withdrawn ₹" + str(amount)
        )

        print("₹ - banking_system_v1.py:53", amount, "withdrawn successfully!")
        print("New balance: ₹ - banking_system_v1.py:54", self.balance)

    def show_transactions(self):

        print("\n Transaction History - banking_system_v1.py:58")

        if len(self.transactions) == 0:
            print("No transactions yet. - banking_system_v1.py:61")
            return

        for transaction in self.transactions:
            print(transaction)


class Bank:

    def __init__(self):
        self.accounts = []
        self.next_account_number = 1001

    def create_account(self, name, pin, balance):

        account = BankAccount(
            self.next_account_number,
            name,
            pin,
            balance
        )

        self.accounts.append(account)

        self.next_account_number = self.next_account_number + 1

        return account

    def find_account(self, account_number):

        for account in self.accounts:

            if account.account_number == account_number:
                return account

        return None


def main():

    bank = Bank()

    while True:

        print("\n================================ - banking_system_v1.py:105")
        print("BANKING MANAGEMENT SYSTEM - banking_system_v1.py:106")
        print("================================ - banking_system_v1.py:107")
        print("1. Create Account - banking_system_v1.py:108")
        print("2. Login - banking_system_v1.py:109")
        print("3. Search Account - banking_system_v1.py:110")
        print("4. Exit - banking_system_v1.py:111")

        choice = input("Enter your choice: ")

        # Create Account
        if choice == "1":

            print("\n Create Account - banking_system_v1.py:118")

            name = input("Enter your name: ")

            pin = input("Create a 4-digit PIN: ")

            if len(pin) != 4 or not pin.isdigit():
                print("PIN must contain exactly 4 digits! - banking_system_v1.py:125")
                continue

            balance = float(input("Enter opening balance: "))

            if balance < 0:
                print("Balance cannot be negative! - banking_system_v1.py:131")
                continue

            account = bank.create_account(
                name,
                pin,
                balance
            )

            print("\nAccount created successfully! - banking_system_v1.py:140")
            print("Your account number is: - banking_system_v1.py:141", account.account_number)

        # Login
        elif choice == "2":

            print("\n Login - banking_system_v1.py:146")

            account_number = int(
                input("Enter account number: ")
            )

            account = bank.find_account(account_number)

            if account is None:
                print("Account not found! - banking_system_v1.py:155")
                continue

            pin = input("Enter PIN: ")

            if account.login(pin) == False:
                print("Incorrect PIN! - banking_system_v1.py:161")
                continue

            print("\nLogin successful! - banking_system_v1.py:164")
            print("Welcome, - banking_system_v1.py:165", account.name)

            # Account menu
            while True:

                print("\n ACCOUNT MENU - banking_system_v1.py:170")
                print("1. Deposit - banking_system_v1.py:171")
                print("2. Withdraw - banking_system_v1.py:172")
                print("3. Check Balance - banking_system_v1.py:173")
                print("4. Account Details - banking_system_v1.py:174")
                print("5. Transaction History - banking_system_v1.py:175")
                print("6. Logout - banking_system_v1.py:176")

                account_choice = input(
                    "Enter your choice: "
                )

                if account_choice == "1":

                    amount = float(
                        input("Enter deposit amount: ")
                    )

                    account.deposit(amount)

                elif account_choice == "2":

                    amount = float(
                        input("Enter withdrawal amount: ")
                    )

                    account.withdraw(amount)

                elif account_choice == "3":

                    print(
                        "Current balance: ₹",
                        account.balance
                    )

                elif account_choice == "4":

                    account.show_details()

                elif account_choice == "5":

                    account.show_transactions()

                elif account_choice == "6":

                    print("Logged out successfully! - banking_system_v1.py:215")
                    break

                else:

                    print("Invalid choice! - banking_system_v1.py:220")

        # Search Account
        elif choice == "3":

            print("\n Search Account - banking_system_v1.py:225")

            account_number = int(
                input("Enter account number: ")
            )

            account = bank.find_account(account_number)

            if account is None:
                print("Account not found! - banking_system_v1.py:234")

            else:
                print("\nAccount found! - banking_system_v1.py:237")
                print("Account Number: - banking_system_v1.py:238", account.account_number)
                print("Name: - banking_system_v1.py:239", account.name)
                print("Balance: ₹ - banking_system_v1.py:240", account.balance)

        # Exit
        elif choice == "4":

            print("\nThank you for using the Banking Management System! - banking_system_v1.py:245")
            print("Goodbye! - banking_system_v1.py:246")
            break

        else:

            print("Invalid choice! - banking_system_v1.py:251")


main()