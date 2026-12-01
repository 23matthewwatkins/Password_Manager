from vault import PasswordVault
import password_generator

def display_menu():
    #Function displays options for the user to enter, doesn't include input yet
    print("---------------------------")
    print("1: Add Password\n2: View Passwords\n3: Search Passwords\n4: Delete Password\n5: Password Generator\n6: Exit")

#Main function
def main():
    vault = PasswordVault()

    while True: 
        display_menu()

        choice = input("Which option do you choose: ")

        #if user chooses to add password
        if choice == "1":

            print("\n----Add Password----")

            website = input("Enter Website: ")
            username = input("Enter Username: ")
            password = input("Enter Password: ")

            if password == '' or website == '' or username == '':
                print("All fields are required")

            else:
                vault.add_password(website, username, password)

        #if user chooses to view password
        elif choice == "2":
            vault.view_passwords()
        
        #if user chooses to search passwords
        elif choice == "3":
            website = input("Enter website to search: ")
            
            vault.search_password(website)

        #if user chooses to delete passwords
        elif choice == "4":
            website = input("Enter website to delete: ")

            vault.delete_password(website)
        
        #if user chooes to generate random password
        elif choice == "5":
            password_length = int(input("Password Length: ")) #asks user for how long the random password should be
            password = password_generator.password_generator(password_length) #calls function to generate random password
            print("Your password: " + password) #displays password for user to see
            
            #asks user if they want to save password to a website
            save_password = input("Do you wish to save the password (y/n): ")
        
            if save_password.upper() == "Y" or "YES": #if user says Yes, the login info is saved
                website = input("Enter Website: ") #website user wants saved
                username = input("Enter Username: ") #username user wants saved
                vault.add_password(website, username, password)

        #if user chooses to quit the program
        elif choice == "6":
            print("Ending password manager.")
            break

main()