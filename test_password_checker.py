import unittest
from password_checker import is_valid_password

class TestPasswordValidation(unittest.TestCase):

    def test_valid_passwords(self):
        valid_passwords = [
            "Passwort1",
            "Abcdefg9",
            "MeinPass123",
            "TestPassW0rd",
            "Zz9zzzzzz"
        ]
        for pw in valid_passwords:
            with self.subTest(pw=pw):
                self.assertTrue(is_valid_password(pw))

    def test_invalid_passwords(self):
        invalid_passwords = [
            "short1A",       # zu kurz
            "alllowercase1", # keine Großbuchstaben
            "ALLUPPERCASE1", # keine Kleinbuchstaben
            "NoNumbersHere", # keine Zahl
            "12345678",      # keine Buchstaben
            "passW0"         # zu kurz
        ]
        for pw in invalid_passwords:
            with self.subTest(pw=pw):
                self.assertFalse(is_valid_password(pw))

if __name__ == "__main__":
    unittest.main()
