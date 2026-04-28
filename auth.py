######################################
# User Authentication and Onboarding #
######################################

import csv
import hashlib
import uuid


def generate_user_db() -> None:
    """Generate the user database file if it does not exist."""

    # -- check existence --------------------------------------------
    try:
        with open("users.csv", "r") as f:
            pass
    except FileNotFoundError:
        # -- create new file ----------------------------------------
        with open("users.csv", "w", newline="") as f:
            fields = ["name", "username", "role", "hashed_password", "uuid_salt"]
            writer = csv.writer(f)
            writer.writerow(fields)
    return None


def username_validation(username: str) -> bool:
    """Returns True if username is unique, alphanumeric and at least 3 characters"""

    if len(username) < 3:
        return False
    for i in username:
        if not i.isalpha():
            return False


    return True


def password_validation(password: str) -> bool:
    """Returns True if password is at least 8 characters long"""

    if len(password) < 8:
        return False
    return True

def hash_password(password: str, salt: str="") -> tuple[str, str]:
    """Returns a tuple of the hashed password and the salt used to hash it."""
    if not salt:
        salt = str(uuid.uuid4())
    hashed_password = hashlib.sha256(
        password.encode() + salt.encode()
    ).hexdigest()
    return hashed_password, salt

def register_user(
    name: str,
    username: str,
    role: str,
    hashed_password: str,
    salt: str) -> None:
    """Register a new user with the given username and password."""

    generate_user_db()
    # -- check user crendentials in the database --------------------
    exists = False
    with open("users.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[1] == username:
                exists = True

    if exists:
        return None

    # -- write new user to the database -----------------------------
    with open("users.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, username, role, hashed_password, salt])
    return None


# def onboarding_username_tk() -> None:
#     """Onboards new users within the TK mainloop."""
#     while True:
#         username = entry.get()
#         if username_validation(username):
#             return None


# def onboarding_password_tk() -> None:
#     """Onboards new users within the TK mainloop."""
#     while True:
#         password = entry.get()
#         if password_validation(password):
#             salt = str(uuid.uuid4())
#             hashed_password = hashlib.sha256(
#                 password.encode() + salt.encode()
#             ).hexdigest()
#             return None


def login_user(username: str, hashed_password: str) -> bool:
    """Returns True if the username and password match a user in the database."""

    with open("users.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[1] == username:
                if hashed_password == row[-2]:
                    return True
    return False
