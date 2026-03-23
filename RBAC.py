# Role-Based Access Control Demo

# Hardcoded "database"
users = {
    "zac": {"role": "admin"},
    "solar": {"role": "user"}
}

# login function
def login(username):
    if username in users:
        print(f"Login successful! Welcome, {username}.")
        return users[username]["role"]
    else:
        print("Login failed: user not found.")
        return None

# Protected actions
def admin_action():
    print("Admin Action: Viewing system configuration...")

def user_action():
    print("User Action: Viewing personal dashboard...")

# Access control logic
def access_control(role):
    if role == "admin":
        admin_action()
    elif role == "user":
        user_action()
    else:
        print("Access denied: unknown role.")


# Program Simulation


print("=== Simple Login Simulation ===")
username_input = input("Enter username (zac or solar): ")

role = login(username_input)

if role:
    print(f"Your role is: {role}")
    access_control(role)
