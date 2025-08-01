import re
def check_password (password):
    if len(password) < 8:
        return "Weak Password: Password must be at least 8 chars"
    if not any(char.isdigit()for char in password):
        return "Weak Password: Password must contain a digit"
    if not any(char.isupper() for char in password):
        return "Weak Password: Password must contain a upper chars"

    if not any(char.islower()for char in password):
        return "Weak Password: Password must contain a lower chars"

    if not re.search(r'[!@#$%^&*()_+\-={}\[\]|\\:;"\'<>,.?/~`°©®™§¶†‡]', password):
        return "Medium: Password must contain a special chars"

    return "Strong: Your password is secured!"

def password_checker():
    while True:
        password= input("Enter your password('exit' to quit):")
        if password == 'exit' :
            print("You will get hacked")
            break

        result = check_password(password)
        print(result)


if __name__ == "__main__":
    password_checker()




