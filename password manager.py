from cryptography.fernet import Fernet
import os

def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    if not os.path.exists("key.key"):
        write_key()
    with open("key.key", "rb") as file:
        key = file.read()
    return key

# The script asks for a master password for compatibility, but
# this simple manager uses a stored Fernet key in `key.key`.
password = input("What is the master password? ")
key = load_key()
fer = Fernet(key)

def view():
    if not os.path.exists("passwords.txt"):
        print("No passwords stored yet.")
        return
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            if not data:
                continue
            user, passw = data.split("|")
            try:
                decrypted = fer.decrypt(passw.encode()).decode()
            except Exception:
                decrypted = "[decryption error]"
            print("Account: " + user + " | Password: " + decrypted)

def add():
    name = input("Account Name: ")
    pwd = input("Password: ")
    
    token = fer.encrypt(pwd.encode()).decode()
    with open("passwords.txt", "a") as f:
        f.write(name + "|" + token + "\n")

while True:
    mode = input("Would you like to add a new password or view existing ones? (view/add). Press q to quit. ").lower()
    if mode == "q":
        break
    
    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode.")
        continue   