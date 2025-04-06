import re
import random
import string

def is_strong_password(password):
    if len(password) < 12:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'[0-9]', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    return True

def generate_strong_password():
    length = 12
    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice("!@#$%^&*(),.?\":{}|<>")
    all_characters = upper + lower + digit + special + ''.join(random.choices(string.ascii_letters + string.digits + "!@#$%^&*()", k=length-4))
    strong_password = ''.join(random.sample(all_characters, len(all_characters)))
    return strong_password

def main():
    print("Welcome! Let's create a strong password together.")
    print("Here are the requirements for a strong password:")
    print("1. At least 12 characters long")
    print("2. At least one uppercase letter (A-Z)")
    print("3. At least one lowercase letter (a-z)")
    print("4. At least one digit (0-9)")
    print("5. At least one special character (e.g., !@#$%^&*)")
    
    password = input("Please enter your password: ")

    if is_strong_password(password):
        print("Great job! Your password is strong and secure.")
    else:
        print("it looks like your password is weak.")
        suggested_password = generate_strong_password()
        print(f"Suggested strong password: {suggested_password}")

if __name__ == "__main__":
    main()
