import unittest
from app import add


class TestApplication(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2, 3), 5)