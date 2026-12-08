# import json

# data = {"name": "Rahul", "pin": 1234, "balance": 10000,"transactions": []}

# with open("atm_data.json", "w") as file:
#     json.dump(data, file, indent=4)

# print("Data atm_data.json mein save ho gaya!")






# import json


# def load_data():
#     with open("atm_data.json", "r") as f:              # [json data ko read karwaya]
#         return json.load(f)


# def save_data(data):
#     with open("atm_data.json", "w") as f:
#         json.dump(data, f, indent=4)


# def check_balance(data):
#     print("Account Holder:", data["name"])
#     print("Current Balance:", data["balance"])


# def deposit_money(data):
#     amount = float(input("Enter amount to deposit: "))
#     if amount > 0:
#         data["balance"] = data["balance"] + amount
#         data["transactions"].append({"type": "Deposit", "amount": amount})
#         save_data(data)
#         print("Deposited! New balance:", data["balance"])
#     else:
#         print("Amount must be greater than 0.")


# def withdraw_money(data):
#     amount = float(input("Enter amount to withdraw: "))
#     if amount <= 0:
#         print("Amount must be greater than 0.")
#     elif amount > data["balance"]:
#         print("Insufficient balance!")
#     else:
#         data["balance"] = data["balance"] - amount
#         data["transactions"].append({"type": "Withdrawal", "amount": amount})
#         save_data(data)
#         print("Withdrawn! New balance:", data["balance"])


# def mini_statement(data):
#     print("\n--- MINI STATEMENT ---")
#     if len(data["transactions"]) == 0:
#         print("No transactions yet.")
#     else:
#         for t in data["transactions"]:
#             print(t["type"], "-", t["amount"])
#     print("Current Balance:", data["balance"])


# data = load_data()
# entered_pin = int(input("Enter your PIN: "))

# if entered_pin != data["pin"]:
#     print("Incorrect PIN!")
# else:
#     while True:
#         print("\n--- WELCOME TO PYTHON ATM ---")
#         print("1. Check Balance")
#         print("2. Deposit Money")
#         print("3. Withdraw Money")
#         print("4. Mini Statement")
#         print("5. Exit")

#         choice = input("Enter your choice: ")

#         if choice == "1":
#             check_balance(data)
#         elif choice == "2":
#             deposit_money(data)
#         elif choice == "3":
#             withdraw_money(data)
#         elif choice == "4":
#             mini_statement(data)
#         elif choice == "5":
#             print("Thank you!")
#             break
#         else:
#             print("Invalid choice.")
            