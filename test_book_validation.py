# test_book_validation.py - unit tests for the input validation added in Assessment 3
import unittest
from book import Book


def try_book(title="Dune", author="Frank Herbert", isbn="9780441172719", available=True, date_add="2024-01-15"):
    book = Book()
    book.set_book_details(title, author, isbn, available, date_add)
    return book


class TestBookValidation(unittest.TestCase):
    def test_correct_data_is_accepted(self):
        self.assertEqual(try_book().get_isbn(), "9780441172719")

    def test_title_as_number_is_rejected(self):
        with self.assertRaises(TypeError):
            try_book(title=12345)

    def test_empty_author_is_rejected(self):
        with self.assertRaises(ValueError):
            try_book(author="")

    def test_isbn_with_letters_is_rejected(self):
        with self.assertRaises(ValueError):
            try_book(isbn="ABC-123")

    def test_isbn_as_number_is_rejected(self):
        with self.assertRaises(TypeError):
            try_book(isbn=9780441172719)

    def test_availability_as_text_is_rejected(self):
        with self.assertRaises(TypeError):
            try_book(available="yes")

    def test_date_that_does_not_exist_is_rejected(self):
        with self.assertRaises(ValueError):
            try_book(date_add="2024-13-45")


if __name__ == "__main__":
    unittest.main()
