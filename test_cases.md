#### Password Manager Test Cases

# Test Case 1: Add Password
Input:
    Option: 1
    Website: google.com
    Username: testuser
    Password: Test123!

Expected Result:
    Login information is saved successfully.
    Information is encrypted and stored in vault_data.enc.

# Test Case 2: View Passwords
Input:
    Option: 2

Expected Result:
    Website: google.com
    Username: testuser
    Password: ********

# Test Case 3: Search Password
Input:
    Option: 3
    Website: google.com

Expected Result:
    Account is found and login information is displayed.
    Website: google.com
    Username: testuser
    Password: Test123!

# Test Case 4: Search for Nonexistent Account
Input:
    Option: 3
    Website: example.com

Expected Result:
    Account not found.

# Test Case 5: Case-Insensitive Search
Input:
    Option: 3
    Website: GOOGLE.COM

Expected Result:
    Account for google.com is successfully found.

# Test Case 6: Empty Login Information
Input:
    Option: 1
    Website: google.com
    Username:
    Password: Test123!

Expected Result:
    All fields are required.
    Account is not saved.

# Test Case 7: Generate Random Password
Input:
    Option: 5
    Password Length: 16
    Save Password: N

Expected Result:
    A random 16-character password is generated.
    Password is not saved to the vault.

# Test Case 8: Generate and Save Password
Input:
    Option: 5
    Password Length: 12
    Save Password: Y
    Website: apple.com
    Username: appleuser

Expected Result:
    A random 12-character password is generated.
    Login information is encrypted and saved.

# Test Case 9: Invalid Password Length
Input:
    Option: 5
    Password Length: abc

Expected Result:
    Please enter a valid number.
    Program returns to the main menu without crashing.

# Test Case 10: Negative Password Length
Input:
    Option: 5
    Password Length: -5

Expected Result:
    Password length must be greater than 0.
    Program returns to the main menu.

# Test Case 11: Zero Password Length
Input:
    Option: 5
    Password Length: 0

Expected Result:
    Password length must be greater than 0.
    Program returns to the main menu.

# Test Case 12: Empty Generated Password Credentials
Input:
    Option: 5
    Password Length: 12
    Save Password: Y
    Website: apple.com
    Username:

Expected Result:
    All fields are required.
    Account is not saved.

# Test Case 13: Encryption
Input:
    Add a new account using Option 1.
    Open the vault_data.enc file.

Expected Result:
    Login information is encrypted.
    Original usernames and passwords are not readable
    as plain text inside the encrypted file.

# Test Case 14: Decryption and Persistent Storage
Input:
    Save an account.
    Exit the program.
    Restart the program.
    Search for the previously saved account.

Expected Result:
    Encrypted information is successfully decrypted.
    Previously saved login information is displayed.

# Test Case 15: Delete Password
Input:
    Option: 4
    Website: google.com

Expected Result:
    Account successfully deleted!
    Changes are saved to the encrypted vault.

# Test Case 16: Verify Permanent Deletion
Input:
    Exit and restart the program.
    Option: 3
    Website: google.com

Expected Result:
    Account not found.

# Test Case 17: Delete Nonexistent Account
Input:
    Option: 4
    Website: example.com

Expected Result:
    Account not found.
    Program continues running.

# Test Case 18: View Empty Vault
Input:
    Use a vault containing no saved accounts.
    Option: 2

Expected Result:
    Your vault is empty.

# Test Case 19: Invalid Menu Option
Input:
    Option: 9

Expected Result:
    Program returns to the main menu without crashing.

# Test Case 20: Exit Program
Input:
    Option: 6

Expected Result:
    Ending password manager.
    Program terminates successfully.
