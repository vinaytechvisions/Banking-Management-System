# 🏦 Banking Management System

A command-line Banking Management System built using Python.

This project was created to practice Python Object-Oriented Programming (OOP) by building a real-world style banking application and gradually improving its data storage.

The project is developed in three versions:

- Version 1: Python + OOP + In-Memory Storage
- Version 2: Python + OOP + JSON File Storage
- Version 3: Python + OOP + SQLite Database

---

## 📌 Project Overview

The Banking Management System allows users to create and manage bank accounts through a command-line interface.

### Features

- Create Account
- Login using account number and PIN
- Deposit Money
- Withdraw Money
- Transfer Money
- Check Balance
- View Transaction History
- View Account Details
- Search Accounts
- Update Customer Information
- Delete/Close Account

The project supports two types of bank accounts:

- Savings Account
- Current Account

---

## 🚀 Project Versions

### Version 1 - Python + OOP

Version 1 focuses mainly on Object-Oriented Programming.

All account information is stored in Python objects while the program is running.

Storage:

Python Objects
      ↓
Dictionary
      ↓
Data exists only while the program is running

When the program is closed, the data is lost.

Run:

python banking_system_v1.py

---

### Version 2 - JSON File Storage

Version 2 keeps the OOP structure and adds permanent storage using JSON.

Account information is saved in:

bank_data.json

This allows account information to remain available after closing and reopening the program.

Storage:

Python Objects
      ↓
JSON
      ↓
bank_data.json

Run:

python banking_system_v2.py

Additional Features:

- Automatic data loading
- Automatic data saving
- JSON serialization
- Data persistence between program runs

---

### Version 3 - SQLite Database

Version 3 upgrades the project from JSON file storage to an SQLite database.

SQLite is included with Python, so no separate database server is required.

The database file is:

bank.db

Storage:

Python Objects
      ↓
SQLite
      ↓
bank.db

Run:

python banking_system_v3.py

Database Tables:

- accounts
- transactions
- meta

The accounts table stores account information.

The transactions table stores transaction history.

The meta table stores application information such as the next account number.

---

## 🧱 OOP Concepts Used

This project was mainly built to practice Object-Oriented Programming in Python.

### Classes and Objects

The project uses classes such as:

- BankAccount
- SavingsAccount
- CurrentAccount
- Transaction
- Bank

### Inheritance

SavingsAccount and CurrentAccount inherit from BankAccount.

Example:

class SavingsAccount(BankAccount):
    ...

class CurrentAccount(BankAccount):
    ...

### Encapsulation

The account PIN is stored internally using:

self._pin

The PIN can be checked or changed through methods such as:

- verify_pin()
- change_pin()

### Polymorphism

Both SavingsAccount and CurrentAccount have different withdrawal rules.

Savings accounts must maintain a minimum balance.

Current accounts can use an overdraft up to a specific limit.

The program can simply call:

account.withdraw(amount)

The appropriate method is used depending on the account type.

### Method Overriding

CurrentAccount overrides the withdraw() method from BankAccount to implement its own overdraft rules.

### Custom Exceptions

The project uses custom exceptions for banking-related errors:

- BankError
- AccountNotFoundError
- InvalidPINError
- InsufficientFundsError
- InvalidAmountError

---

## 💰 Account Types

### Savings Account

- Minimum balance: ₹1,000
- Annual interest rate: 4%

### Current Account

- No minimum balance requirement
- Overdraft limit: ₹5,000

---

## 🏦 Main Menu

========================================
        BANKING MANAGEMENT SYSTEM
========================================

1. Create Account
2. Login
3. Search Account
4. Exit

Enter choice:

---

## 👤 Account Menu

After logging in:

--- Welcome, Vinay (#1001) ---

1. Deposit
2. Withdraw
3. Transfer
4. Check Balance
5. Transaction History
6. Account Details
7. Update Info
8. Delete Account
9. Logout

---

## 💳 Example

Creating a new account:

-- Create Account --

Full name: Vinay
Choose a 4-digit PIN: 1234
Account type (savings/current) [savings]: savings
Opening deposit (0 for none): 5000

Output:

Account created!

Your account number is 1001.
Keep it safe.

---

## 🔄 Project Progression

The main purpose of this project is to understand how the same application can evolve.

Version 1
Python + OOP
     ↓
In-Memory Storage
     ↓
Version 2
Python + OOP + JSON
     ↓
File Storage
     ↓
Version 3
Python + OOP + SQLite
     ↓
Database Storage

The core banking concepts remain similar while the storage system becomes more advanced.

---

## 🛠️ Technologies Used

- Python 3
- Object-Oriented Programming
- JSON
- SQLite
- SQL
- Command Line Interface
- VS Code
- Git
- GitHub

No external Python packages are required.

---

## ▶️ How to Run

### 1. Open the project in VS Code

### 2. Open the VS Code terminal

Go to:

Terminal → New Terminal

### 3. Run Version 1

python banking_system_v1.py

### 4. Run Version 2

python banking_system_v2.py

### 5. Run Version 3

python banking_system_v3.py

If python does not work, try:

py banking_system_v3.py

---

## 📁 Project Structure

Banking-Management-System/
│
├── banking_system_v1.py
├── banking_system_v2.py
├── banking_system_v3.py
├── README.md
├── .gitignore
│
├── bank_data.json    # Created automatically by V2
└── bank.db           # Created automatically by V3

bank_data.json and bank.db are generated automatically when their respective versions are run.

---

## 🔐 Security Note

This project is created for learning purposes.

The current versions store PINs in a simple form and are not suitable for a real banking application.

A real banking system would require stronger security measures such as:

- PIN/password hashing
- Secure authentication
- Encrypted communication
- Access control
- Database security
- Input validation
- Logging and monitoring

---

## 📚 What I Learned

While building this project, I practiced:

- Classes and Objects
- Constructors
- Inheritance
- Encapsulation
- Polymorphism
- Method Overriding
- Custom Exceptions
- Lists and Dictionaries
- JSON File Handling
- File Persistence
- SQLite
- SQL Queries
- Database Transactions
- Command-Line Application Development
- Git and GitHub

---

## 🔮 Future Improvements

Possible improvements for future versions:

- Hash PINs instead of storing them directly
- Hide PIN input using getpass
- Add an admin login
- Add account statements
- Add interest calculation
- Add better input validation
- Add unit testing
- Add a graphical user interface
- Build a web version using Flask or Django
- Improve database security

---

## 👨‍💻 Author

Vinay

This project was built as part of my Python learning journey to practice Object-Oriented Programming and gradually move from basic Python storage to databases.