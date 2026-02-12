from datetime import datetime
import random
import string
import re

# -------------------
# User Class
# -------------------
class User:
    def __init__(self, user_id, name, surname, birthday, email=None, password=None):
        self.user_id = user_id
        self.name = name
        self.surname = surname
        self.birthday = birthday  # datetime object
        self.email = email
        self.password = password

    def get_details(self):
        return f"ID: {self.user_id}, Name: {self.name} {self.surname}, Birthday: {self.birthday.strftime('%Y-%m-%d')}, Email: {self.email}"

    def get_age(self):
        today = datetime.today()
        age = today.year - self.birthday.year
        if (today.month, today.day) < (self.birthday.month, self.birthday.day):
            age -= 1
        return age

# -------------------
# UserService Class
# -------------------
class UserService:
    users = {}  # class attribute to store users

    @classmethod
    def add_user(cls, user):
        cls.users[user.user_id] = user

    @classmethod
    def find_user(cls, user_id):
        return cls.users.get(user_id, None)

    @classmethod
    def delete_user(cls, user_id):
        if user_id in cls.users:
            del cls.users[user_id]

    @classmethod
    def update_user(cls, user_id, user_update):
        user = cls.find_user(user_id)
        if user:
            user.name = user_update.name or user.name
            user.surname = user_update.surname or user.surname
            user.email = user_update.email or user.email
            user.password = user_update.password or user.password
            user.birthday = user_update.birthday or user.birthday

    @classmethod
    def get_number(cls):
        return len(cls.users)

# -------------------
# UserUtil Class
# -------------------
class UserUtil:

    @staticmethod
    def generate_user_id():
        year_prefix = str(datetime.today().year)[-2:]
        random_digits = ''.join(random.choices(string.digits, k=7))
        return int(year_prefix + random_digits)

    @staticmethod
    def generate_password():
        while True:
            password = ''.join(random.choices(
                string.ascii_uppercase +
                string.ascii_lowercase +
                string.digits +
                string.punctuation,
                k=10
            ))
            if UserUtil.is_strong_password(password):
                return password

    @staticmethod
    def is_strong_password(password):
        return (len(password) >= 8 and
                re.search(r'[A-Z]', password) and
                re.search(r'[a-z]', password) and
                re.search(r'\d', password) and
                re.search(r'[\W_]', password))

    @staticmethod
    def generate_email(name, surname, domain):
        return f"{name.lower()}.{surname.lower()}@{domain}"

    @staticmethod
    def validate_email(email):
        pattern = r'^[a-z]+\.[a-z]+@[a-z]+\.[a-z]{2,}$'
        return bool(re.match(pattern, email))
