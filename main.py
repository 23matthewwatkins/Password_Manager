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

        choice = input("Which option do you choose: ") #asks user for what choice they want to include

        #if user chooses to add password
        if choice == "1":

            print("\n----Add Password----")

            website = input("Enter Website: ") #user input website
            username = input("Enter Username: ") #user input username
            password = input("Enter Password: ") #user input password
            #if user doesn't input anything
            if password == '' or website == '' or username == '':
                print("All fields are required")

            else:
                vault.add_password(website, username, password) #adds website

        #if user chooses to view password
        elif choice == "2":
            vault.view_passwords() #shows all passwords
        
        #if user chooses to search passwords
        elif choice == "3":
            website = input("Enter website to search: ") #asks user for a website to input
            vault.search_password(website) #searches for website based on user input

        #if user chooses to delete passwords
        elif choice == "4":
            website = input("Enter website to delete: ")

            vault.delete_password(website)
            
        #if user chooes to generate random password
        elif choice == "5":
            try:
                password_length = int(input("Password Length: ")) #asks user for how long the random password should be
            except ValueError:
                print("Please enter a valid number.")
                continue

            if password_length <= 0:
                print("Password length must be greater than 0.")
                continue
            password = password_generator.password_generator(password_length) #calls function to generate random password
            print("Your password: " + password) #displays password for user to see
            
            #asks user if they want to save password to a website
            save_password = input("Do you wish to save the password (y/n): ")
            if save_password.upper() == "Y" or save_password.upper() == "YES": #if user says Yes, the login info is saved
                website = input("Enter Website: ") #website user wants saved
                username = input("Enter Username: ") #username user wants saved
                #makes sure user enters valid credentials
                if password == '' or website == '' or username == '':
                    print("All fields are required")
                else:
                    vault.add_password(website, username, password)

        #if user chooses to quit the program
        elif choice == "6":
            print("Ending password manager.")
            break

        #if user enters an invalid option
        else:
            print("Invalid option. Please choose between 1 and 6.")

main()