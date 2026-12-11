 🏧 Python ATM Management System

A beginner-friendly, menu-driven ATM simulation built with **Python** and **JSON**.

Practice Python functions, conditions, loops, dictionaries, lists, and file handling through a small real-world-style project.

---

📌 About the Project

The **Python ATM Management System** is a command-line application that simulates basic ATM operations. It reads account information from `atm_data.json`, checks the entered PIN, and lets the user perform simple banking operations.

Account balance and transaction history are saved back to the JSON file, so the updated data remains available when the program is run again.

> **Note:** This project is created for learning and practice. It is not connected to a real bank.

✨ Features

- 🔐 **PIN Verification** — checks the PIN before showing the ATM menu.
- 💰 **Check Balance** — displays the account holder's name and current balance.
- ➕ **Deposit Money** — adds a valid deposit to the account balance.
- ➖ **Withdraw Money** — withdraws money when the amount is valid and sufficient balance is available.
- 🧾 **Mini Statement** — displays the saved deposit and withdrawal transactions.
- 💾 **JSON Data Storage** — saves the updated balance and transaction history.

🗂️ Project Structure

```text
Python-ATM-Management-System/
│
├── main.py          # Main Python program
├── atm_data.json    # Account information and transaction history
└── README.md        # Project documentation
```

🛠️ Built With

- **Language:** Python 3
- **Data Storage:** JSON
- **Python Module:** `json` (built-in)

No third-party Python packages are required.

🚀 Getting Started

1. Download the project

Clone your repository:

```bash
git clone <your-repository-link>
```

Or download the repository as a ZIP file and extract it.

2. Open the project folder

Make sure these files are in the same folder:

- `main.py`
- `atm_data.json`

3. Check the Python file

Open `main.py`. In the uploaded version, the Python statements currently have `#` at the beginning, which makes them comments. Remove those comment markers from the program code before running it.

4. Run the program

Open a terminal in the project folder and execute:

```bash
python main.py
```

If your system uses the `python3` command, run:

```bash
python3 main.py
```

5. Enter the account PIN

Enter the PIN that is stored in your own `atm_data.json` file.

🖥️ ATM Menu

After successful PIN verification, the program displays this menu:

| Option | Operation |
|:---:|---|
| 1 | Check Balance |
| 2 | Deposit Money |
| 3 | Withdraw Money |
| 4 | Mini Statement |
| 5 | Exit |

📁 JSON Data Format

The `atm_data.json` file stores account details and a list of transactions.

```json
{
    "name": "Account Holder",
    "pin": "Your PIN",
    "balance": 10000,
    "transactions": [
        {
            "type": "Deposit",
            "amount": 500
        },
        {
            "type": "Withdrawal",
            "amount": 200
        }
    ]
}
```

The values above are only an example of the data structure. Use your own practice data in the project.

🧠 Python Concepts Practiced

| Concept | Where it is used |
|---|---|
| Variables | Storing account details, amounts, and menu choices |
| Functions | Separating ATM operations into reusable functions |
| `if`, `elif`, `else` | Checking PIN, menu choices, and transaction conditions |
| `while` loop | Keeping the ATM menu running until Exit is selected |
| Lists | Storing transaction history |
| Dictionaries | Storing account and transaction details |
| File Handling | Opening and updating the JSON file |
| JSON | Reading and writing account data |

🔄 How It Works

1. The program reads account information from `atm_data.json`.
2. The user enters a PIN.
3. The program checks whether the PIN is correct.
4. If the PIN is correct, the ATM menu is displayed.
5. The user selects an operation.
6. The program performs the selected operation and saves updated data when a transaction is made.
7. The menu continues until the user selects Exit.

⚠️ Important Notes

- Keep `main.py` and `atm_data.json` in the same folder.
- Use practice data only.
- The PIN is stored as plain text in the JSON file. This is **not secure** and must not be used for real banking or personal financial information.
- This is a basic learning project, not a production-ready banking application.

🎯 Project Goal

To understand how Python can be used to build a menu-driven application and how JSON files can store and update data.

---

<div align="center">

**Made with Python 🐍 | Learning by Building**

</div>

