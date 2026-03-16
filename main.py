import tkinter as tk
from tkinter import messagebox
import json
import os

from encryption import encrypt_password
from generator import generate_password

DATA_FILE = "passwords.json"
MASTER_PASSWORD = "admin123"


# Load stored passwords
def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as file:
        return json.load(file)


# Save passwords
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# Add password
def add_password():
    website = website_entry.get()
    username = username_entry.get()
    password = password_entry.get()

    if website == "" or username == "" or password == "":
        messagebox.showerror("Error", "All fields required")
        return

    encrypted = encrypt_password(password)

    data = load_data()
    data[website] = {
        "username": username,
        "password": encrypted
    }

    save_data(data)

    messagebox.showinfo("Success", "Password Saved")

    website_entry.delete(0, tk.END)
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)


# Generate password
def generate():
    password = generate_password()
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)


# View saved passwords
def view_passwords():
    data = load_data()

    view_window = tk.Toplevel(root)
    view_window.title("Stored Passwords")

    row = 0
    for website, info in data.items():
        tk.Label(view_window, text=f"Website: {website}").grid(row=row, column=0)
        tk.Label(view_window, text=f"Username: {info['username']}").grid(row=row, column=1)
        tk.Label(view_window, text=f"Encrypted Password: {info['password']}").grid(row=row, column=2)
        row += 1


# Login function
def login():
    entered = master_entry.get()

    if entered == MASTER_PASSWORD:
        login_window.destroy()
        open_main_window()
    else:
        messagebox.showerror("Error", "Wrong Master Password")


# Main window
def open_main_window():
    global root
    global website_entry
    global username_entry
    global password_entry

    root = tk.Tk()
    root.title("Password Manager")
    root.geometry("400x300")

    tk.Label(root, text="Website").pack()
    website_entry = tk.Entry(root)
    website_entry.pack()

    tk.Label(root, text="Username").pack()
    username_entry = tk.Entry(root)
    username_entry.pack()

    tk.Label(root, text="Password").pack()
    password_entry = tk.Entry(root)
    password_entry.pack()

    tk.Button(root, text="Generate Password", command=generate).pack(pady=5)

    tk.Button(root, text="Save Password", command=add_password).pack(pady=5)

    tk.Button(root, text="View Passwords", command=view_passwords).pack(pady=5)

    root.mainloop()


# Login window
login_window = tk.Tk()
login_window.title("Login")
login_window.geometry("300x150")

tk.Label(login_window, text="Enter Master Password").pack(pady=10)

master_entry = tk.Entry(login_window, show="*")
master_entry.pack()

tk.Button(login_window, text="Login", command=login).pack(pady=10)

login_window.mainloop()