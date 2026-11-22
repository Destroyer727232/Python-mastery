class WeakPasswordError(Exception):
    pass


def check_password(password):
    if len(password) < 8:
        raise WeakPasswordError("Weak password: needs at least 8 characters")
    

try:
    password = input("Enter a password: ")
    check_password(password)
except WeakPasswordError as e:
    print(e)  
else:
    print("Password accepted")