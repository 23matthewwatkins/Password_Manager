import json
import os
from encryption import encrypt_data, decrypt_data

class PasswordVault:
    def __init__(self):
        self.credentials = []
        self.load_passwords()

    #function for adding a new account to the vault
    def add_password(self, website, username, password):

        account = {
            "website": website,
            "username": username,
            "password": password
        }

        self.credentials.append(account)
        self.save_passwords()

        print("\nAccount successfully added!")


    #display all accounts in the vault
    def view_passwords(self):

        if len(self.credentials) == 0:

            print("\nYour vault is empty.")
            return

        print("\n===== SAVED ACCOUNTS =====")

        for account in self.credentials:

            print("-------------------------")
            print("Website:", account["website"])
            print("Username:", account["username"])
            print("Password: ********")


    #search for an account using the website
    def search_password(self, website):
        for account in self.credentials:
            if account["website"].lower() == website.lower():

                print("\n===== ACCOUNT FOUND =====")
                print("Website:", account["website"])
                print("Username:", account["username"])
                print("Password:", account["password"])

                return
        print("\nAccount not found.")


    #delete an account using its website
    def delete_password(self, website):
        for account in self.credentials:
            if account["website"].lower() == website.lower():
                self.credentials.remove(account)
                self.save_passwords()
                print("\nAccount successfully deleted!")

                return

        print("\nAccount not found.")

    #saves accounts to a file
    def save_passwords(self):
        data = json.dumps(self.credentials, indent=4)
        encrypted_data = encrypt_data(data)

        with open("vault_data.enc", "wb") as file:
            file.write(encrypted_data)


    #loads accounts from a file
    def load_passwords(self):
        if os.path.exists("vault_data.enc"):
            with open("vault_data.enc", "rb") as file:
                encrypted_data = file.read()

            decrypted_data = decrypt_data(encrypted_data)
            self.credentials = json.loads(decrypted_data)

        elif os.path.exists("vault_data.json"):
            with open("vault_data.json", "r") as file:
                self.credentials = json.load(file)

            self.save_passwords()
