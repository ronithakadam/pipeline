
import unittest
//
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 20), 30)

    def test_subtract(self):
        self.assertEqual(subtract(30, 10), 20)

    def test_add_another(self):
        self.assertEqual(add(5, 5), 10)

if __name__ == "__main__":
    unittest.main()
