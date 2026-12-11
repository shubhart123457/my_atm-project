Python ATM Management System
A simple command-line ATM project made with Python and JSON. The project demonstrates how to read and update account information stored in a JSON file.


Features
- PIN verification
- Check account balance
- Deposit money
- Withdraw money
- Prevent deposits or withdrawals that are zero or negative
- Prevent withdrawals greater than the available balance
- View a mini statement of transactions
- Save updated balance and transaction history in the JSON file
Project Files


File	Description
main.py	Contains the Python code for the ATM menu and its functions.
atm_data.json	Stores the account holder's name, PIN, balance, and transaction history.


Requirements
- Python 3
- No external libraries are required. The project uses Python's built-in json module.

- 
How to Run
1. Download or clone this repository.
2. Keep main.py and atm_data.json in the same folder.
3. Open main.py in your code editor.
4. Important: The Python statements in the uploaded main.py currently start with #, so they are comments and will not execute. Remove the leading # from the code before running it.
5. Open a terminal in the project folder.
6. Run:
   python main.py
7. Enter the PIN stored in atm_data.json to access the ATM menu.

   
ATM Menu
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Mini Statement
5. Exit


Concepts Used
- Python functions
- Conditional statements (if, elif, else)
- while loop
- User input and output
- Lists and dictionaries
- File handling (open)
- JSON operations (json.load and json.dump)
Important Note
This is an educational/demo project, not a real banking application. The PIN is stored as plain text in the JSON file. Do not use real account details, PINs, or financial information.
