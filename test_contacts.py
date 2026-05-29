import unittest

def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 10

class TestContactFunctions(unittest.TestCase):

    def test_valid_phone(self):
        self.assertTrue(validate_phone("9876543210"))

    def test_invalid_phone(self):
        self.assertFalse(validate_phone("123"))

if __name__ == "__main__":
    unittest.main()