# User Management System

This project implements a simple **User Management System** in Python using Object-Oriented Programming (OOP).  
It includes classes for managing users, utility functions, and unit tests.

---

## Classes

### 1. User
Represents a user with attributes:
- `user_id` (int)
- `name` (str)
- `surname` (str)
- `birthday` (datetime)
- `email` (str)
- `password` (str)

**Methods:**
- `get_details()` – Returns formatted string with user details.
- `get_age()` – Returns the age of the user.

### 2. UserService
Manages multiple users.

**Class Attribute:**
- `users` – dictionary storing User objects (`user_id` as key).

**Class Methods:**
- `add_user(user)` – Adds a user.
- `find_user(user_id)` – Finds a user by ID.
- `delete_user(user_id)` – Deletes a user.
- `update_user(user_id, user_update)` – Updates user details.
- `get_number()` – Returns number of users.

### 3. UserUtil
Static utility methods for users.

**Static Methods:**
- `generate_user_id()` – Generates a unique 9-digit user ID.
- `generate_password()` – Generates a strong password.
- `is_strong_password(password)` – Checks password strength.
- `generate_email(name, surname, domain)` – Generates email.
- `validate_email(email)` – Validates email format.

---

## How to Run

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd user_management
