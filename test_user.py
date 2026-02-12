import unittest
from datetime import datetime
from user import User, UserService, UserUtil

# -------------------
# Test User Class
# -------------------
class TestUser(unittest.TestCase):
    def test_get_age(self):
        user = User(1, "John", "Doe", datetime(2000, 2, 15))
        age = user.get_age()
        self.assertTrue(age in [datetime.today().year - 2000, datetime.today().year - 2000 - 1])

    def test_get_details(self):
        user = User(1, "John", "Doe", datetime(2000, 2, 15), "john.doe@test.com")
        self.assertIn("John Doe", user.get_details())

# -------------------
# Test UserService Class
# -------------------
class TestUserService(unittest.TestCase):
    def setUp(self):
        # Clear users before each test
        UserService.users = {}

    def test_add_find_delete_user(self):
        user = User(1, "Alice", "Smith", datetime(1995, 5, 20))
        UserService.add_user(user)
        self.assertEqual(UserService.find_user(1).name, "Alice")
        UserService.delete_user(1)
        self.assertIsNone(UserService.find_user(1))

    def test_update_user(self):
        user = User(2, "Bob", "Brown", datetime(1990, 1, 1))
        UserService.add_user(user)
        update_user = User(2, "Robert", None, None)
        UserService.update_user(2, update_user)
        self.assertEqual(UserService.find_user(2).name, "Robert")

    def test_get_number(self):
        user1 = User(1, "Alice", "Smith", datetime(1995, 5, 20))
        user2 = User(2, "Bob", "Brown", datetime(1990, 1, 1))
        UserService.add_user(user1)
        UserService.add_user(user2)
        self.assertEqual(UserService.get_number(), 2)

# -------------------
# Test UserUtil Class
# -------------------
class TestUserUtil(unittest.TestCase):
    def test_generate_password_strength(self):
        pwd = UserUtil.generate_password()
        self.assertTrue(UserUtil.is_strong_password(pwd))

    def test_email_generation_validation(self):
        email = UserUtil.generate_email("John", "Doe", "example.com")
        self.assertTrue(UserUtil.validate_email(email))

    def test_generate_user_id(self):
        user_id = UserUtil.generate_user_id()
        self.assertEqual(len(str(user_id)), 9)  # 9 digits

if __name__ == "__main__":
    unittest.main()
