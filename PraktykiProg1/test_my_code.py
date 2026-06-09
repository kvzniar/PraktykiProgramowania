import unittest
from my_code import Add


class TestAdd(unittest.TestCase):

    # pusty ciag -> 0
    def test_empty(self):
        self.assertEqual(Add(""), 0)

    # jedna liczba
    def test_single(self):
        self.assertEqual(Add("1"), 1)

    # dwie liczby
    def test_two_numbers(self):
        self.assertEqual(Add("1,2"), 3)

    # wiele liczb
    def test_many_numbers(self):
        self.assertEqual(Add("1,2,3,4,5"), 15)

    # nowa linia jako separator
    def test_newline_separator(self):
        self.assertEqual(Add("1\n2,3"), 6)

    # nieprawidlowe dane
    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            Add("1,\n")

    def test_invalid_empty_part(self):
        with self.assertRaises(ValueError):
            Add("1,,2")


if __name__ == "__main__":
    unittest.main()
