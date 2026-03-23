# Simple Authentication & Role-Based Access Control Demo

This project is a minimal Python script that demonstrates:

- Authentication (simulated login using a hardcoded username)
- Roles (admin and user)
- Access Control (each role can access only its own protected action)

## Users

- **zac** → admin  
- **solar** → user  

## CIA Triad Focus

This demo demonstrates **Confidentiality** by restricting access:

- Only Zac (admin) can access admin actions.
- Only Solar (user) can access user actions.

This ensures that information and actions are only available to authorized roles.

## Run the Script

1. Open a terminal in the project folder  
2. Run:RBAC.py
3. When prompted, enter either:

- `zac` (admin)
- `solar` (user)

The script will show different actions depending on the role.

## Files Included

- `app.py` — main Python script  
- `README.md` — project explanation  


