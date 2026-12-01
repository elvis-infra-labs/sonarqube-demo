import hashlib

# Security Hotspot: weak hashing algorithm (MD5)
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def check_status(status):
    unused_variable = "hello"  # Code Smell: unused variable

    # Bug: identical expression on both sides of ==
    if status == status:
        print("Status is valid")
    else:
        print("Invalid")

    # TODO: remove this later (Code Smell)
    return True

def broken_check(val):
    if val == val:  # Intentional Bug!
        return 1 / 0  # Intentional Bug (ZeroDivisionError)!
    return 0