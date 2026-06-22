from cryptography.fernet import Fernet
import os

# Create key if it doesn't exist
if not os.path.exists("key.key"):
    key = Fernet.generate_key()
    with open("key.key", "wb") as f:
        f.write(key)

# Load key
with open("key.key", "rb") as f:
    key = f.read()

fer = Fernet(key)

while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        account = input("Enter account name: ")
        password = input("Enter password: ")

        encrypted_password = fer.encrypt(password.encode()).decode()

        with open("passwords.txt", "a") as f:
            f.write(f"{account}|{encrypted_password}\n")

        print("Password saved successfully!")

    elif choice == "2":
        try:
            with open("passwords.txt", "r") as f:
                for line in f.readlines():
                    account, encrypted_password = line.strip().split("|")
                    decrypted_password = fer.decrypt(
                        encrypted_password.encode()
                    ).decode()

                    print(f"Account: {account}")
                    print(f"Password: {decrypted_password}")
                    print("-" * 30)

        except FileNotFoundError:
            print("No passwords stored yet.")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")