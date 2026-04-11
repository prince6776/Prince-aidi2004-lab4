import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):

    def test_greet(self):
        result = greet("Prince Solanki")
        self.assertIn("Prince Solanki", result)
        self.assertIn("AIDI 2004", result)

    def test_farewell(self):
        result = farewell("Prince Solanki")
        self.assertIn("Prince Solanki", result)

if __name__ == "__main__":
    unittest.main()