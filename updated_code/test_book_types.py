# test_book_types.py - tests for HardcopyBook and EBook (run with: python -m unittest -v)
import io
import unittest
from contextlib import redirect_stdout
from datetime import date

from book import Book
from book_types import EBook, HardcopyBook


def make_hardcopy():
    book = HardcopyBook()
    book.set_book_details("1984", "George Orwell", "9780451524935", True, "2024-05-02")
    book.set_shelf_number("A-12")
    return book


def make_ebook():
    book = EBook()
    book.set_book_details("The Hobbit", "J. R. R. Tolkien", "9780547928227", True, "2025-06-30")
    book.set_license_end_date("2027-06-30")
    return book


def shown(book):
    """Returns the text printed by display_book_details()."""
    out = io.StringIO()
    with redirect_stdout(out):
        book.display_book_details()
    return out.getvalue()


class TestHardcopyBook(unittest.TestCase):
    def test_is_a_book(self):
        self.assertIsInstance(make_hardcopy(), Book)

    def test_shows_shelf_number(self):
        self.assertIn("Shelf number: A-12", shown(make_hardcopy()))

    def test_can_be_borrowed(self):
        book = make_hardcopy()
        self.assertTrue(book.borrow_book())
        self.assertFalse(book.borrow_book())


class TestEBook(unittest.TestCase):
    def test_is_a_book(self):
        self.assertIsInstance(make_ebook(), Book)

    def test_shows_license_end_date(self):
        self.assertIn("License ends: 2027-06-30", shown(make_ebook()))

    def test_license_valid_before_end_date(self):
        self.assertTrue(make_ebook().is_license_valid(date(2026, 12, 3)))

    def test_license_not_valid_after_end_date(self):
        self.assertFalse(make_ebook().is_license_valid(date(2027, 7, 1)))


class TestBothTypesTogether(unittest.TestCase):
    def test_sort_both_types_by_isbn(self):
        books = [make_ebook(), make_hardcopy()]      # ISBNs ...8227 and ...4935
        Book.sort_book_data(books)
        self.assertEqual(books[0].get_isbn(), "9780451524935")


if __name__ == "__main__":
    unittest.main()
