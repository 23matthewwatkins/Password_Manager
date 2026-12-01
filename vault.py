import json
import os

class PasswordVault:   
    def __init__(self):
        self.credentials = []
        
        if os.path.exists("vault_data.json"):
            with open("vault_data.json", "r") as file:
                self.credentials = json.load(file)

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
        with open("vault_data.json", "w") as file:
            json.dump(self.credentials, file, indent=4)


    #loads accounts from a file
    def load_passwords(self):
        if os.path.exists("vault_data.json"):
            with open("vault_data.json", "r") as file:
                self.credentials = json.load(file)
