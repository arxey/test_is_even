import unittest

def is_even(number):
    return number % 2 == 0

# unittest
class TestIsEven(unittest.TestCase):
    def test_four_is_even(self):
        self.assertTrue(is_even(4))

if __name__ == "__main__":
    unittest.main()

# pytest
def is_even(number):
    return number % 2 == 0

def test_four_is_even():
    assert is_even(4) is True