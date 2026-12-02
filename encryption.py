from cryptography.fernet import Fernet
import os

#creates encryption key
def generate_key():

    key = Fernet.generate_key()

    with open("secret.key", "wb") as file:
        file.write(key)


#Loads existing encryption key
def load_key():
    with open("secret.key", "rb") as file:
        return file.read()

#data encryption
def encrypt_data(data):
    key = load_key()
    cipher = Fernet(key)

    encrypted_data = cipher.encrypt(data.encode())

    return encrypted_data


#data decryption
def decrypt_data(data):
    key = load_key()
    cipher = Fernet(key)

    decrypted_data = cipher.decrypt(data)

    return decrypted_data.decode()

#key creation if one doesn't exist already
if not os.path.exists("secret.key"):
    if os.path.exists("vault_data.enc"):
        raise FileNotFoundError("Encryption key is missing.")

    generate_key()