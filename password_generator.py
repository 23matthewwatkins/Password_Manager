import secrets
import string

#function generates a random password with a random length
def password_generator(size):

    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation
    
    #holds the random list of password characters
    characters = letters + numbers + symbols

    #empty password string to hold the randomly generated password
    password = ''

    #adds random characters from the 'characters' string into the 'password' string 
    for i in range(size):
        password += secrets.choice(characters)
    
    return password

#test cases
#print(generate_password(15))
#print(generate_password(5))
#print(generate_password(11))