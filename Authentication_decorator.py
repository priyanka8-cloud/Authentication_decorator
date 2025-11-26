# ---------- DECORATOR ----------
def authenticate(func):
    def wrapper():
        username = input("Enter username: ")
        password = input("Enter password: ")

        # Read users from file
        valid = False
        with open("users.txt") as f:
            for line in f:
                u, p = line.strip().split(",")
                if username == u and password == p:
                    valid = True
                    break

        # Log attempt
        with open("login_log.txt", "a") as log:
            log.write(f"{username} - {'Success' if valid else 'Failed'}\n")

        if valid:
            return func()
        else:
            print("Access Denied")
    return wrapper


# ---------- FUNCTIONS WITH DECORATOR ----------

@authenticate
def view_account():
    print("Account Details: Balance = ₹25,000")

@authenticate
def update_account():
    print("Account Updated Successfully!")


# ---------- TEST ----------
view_account()
update_account()
