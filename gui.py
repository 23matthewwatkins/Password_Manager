from vault import PasswordVault
import customtkinter as ctk

vault = PasswordVault()

#add password function
def add_password():
    def add_password():
        website = website_entry.get()
        username = username_entry.get()
        password = password_entry.get()

    if website == "" or username == "" or password == "":
        print("All fields are required")
        return

    vault.add_password(website, username, password)

    website_entry.delete(0, "end")
    username_entry.delete(0, "end")
    password_entry.delete(0, "end")


#change appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#create the main window
app = ctk.CTk()
app.title("Password Manager")
app.geometry("600x450")

# the title
title = ctk.CTkLabel(
    app,
    text="Password Manager",
    font=("Arial", 24)
)
title.pack(pady=20)

#the website input
website_entry = ctk.CTkEntry(
    app,
    placeholder_text="Website"
)
website_entry.pack(pady=10)

#the username input
username_entry = ctk.CTkEntry(
    app,
    placeholder_text="Username"
)
username_entry.pack(pady=10)

#the password input
password_entry = ctk.CTkEntry(
    app,
    placeholder_text="Password",
    show="*"
)
password_entry.pack(pady=10)

#adds account button
add_button = ctk.CTkButton(
    app,
    text="Add Account",
    command=add_password
)
add_button.pack(pady=15)

#keeps the window running
app.mainloop()
