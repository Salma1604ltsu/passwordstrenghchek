import re
import random
import string
import tkinter as tk
from tkinter import messagebox

def check_password_requirements(password):
    missing = []
    if len(password) < 12:
        missing.append("at least 12 characters")
    if not re.search(r'[A-Z]', password):
        missing.append("at least one uppercase letter (A-Z)")
    if not re.search(r'[a-z]', password):
        missing.append("at least one lowercase letter (a-z)")
    if not re.search(r'[0-9]', password):
        missing.append("at least one digit (0-9)")
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        missing.append("at least one special character (e.g., !@#$%^&*)")
    return missing

def generate_strong_password():
    length = 12
    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice("!@#$%^&*(),.?\":{}|<>")
    all_characters = upper + lower + digit + special + ''.join(random.choices(string.ascii_letters + string.digits + "!@#$%^&*(),.?\":{}|<>", k=length-4))
    strong_password = ''.join(random.sample(all_characters, len(all_characters)))
    return strong_password

def check_password():
    password = password_entry.get()
    missing = check_password_requirements(password)
    if not missing:
        result_label.config(text="Great job! Your password is strong and secure.", fg="green")
        messagebox.showinfo("Password Check", "Great job! Your password is strong and secure.")
    else:
        missing_text = "Please add:\n- " + "\n- ".join(missing)
        result_label.config(text=missing_text, fg="red")
        suggested_password = generate_strong_password()
        messagebox.showwarning("Password Check", f"Your password is missing:\n{', '.join(missing)}\n\nSuggested strong password:\n{suggested_password}")

# Create the main window
root = tk.Tk()
root.title("Strong Password Checker")

# Instructions label
instructions = (
    "Password requirements:\n"
    "1. At least 12 characters long\n"
    "2. At least one uppercase letter (A-Z)\n"
    "3. At least one lowercase letter (a-z)\n"
    "4. At least one digit (0-9)\n"
    "5. At least one special character (e.g., !@#$%^&*)"
)
label_instructions = tk.Label(root, text=instructions, justify="left")
label_instructions.pack(padx=10, pady=10)

# Password entry
password_label = tk.Label(root, text="Enter your password:")
password_label.pack(padx=10, pady=(0,5))

password_entry = tk.Entry(root, show="*", width=40)
password_entry.pack(padx=10, pady=(0,5))

# Result label for detailed feedback below entry
result_label = tk.Label(root, text="", justify="left")
result_label.pack(padx=10, pady=(0,10))

# Check button
check_button = tk.Button(root, text="Check Password", command=check_password)
check_button.pack(padx=10, pady=10)

# Run the GUI event loop
root.mainloop()
