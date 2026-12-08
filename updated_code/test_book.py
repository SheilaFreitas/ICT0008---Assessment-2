# test_book.py - automatic tests for the Book class (run with: python -m unittest -v)
import unittest
from book import Book


def make_book(isbn="9780451524935", available=True):
    book = Book()
    book.set_book_details("1984", "George Orwell", isbn, available, "2024-05-02")
    return book


class TestBook(unittest.TestCase):
    def test_borrow_available_book(self):
        book = make_book()
        self.assertTrue(book.borrow_book())

    def test_borrow_same_book_twice(self):
        book = make_book()
        book.borrow_book()
        self.assertFalse(book.borrow_book())

    def test_return_borrowed_book(self):
        book = make_book()
        book.borrow_book()
        self.assertTrue(book.return_book())

    def test_return_book_that_was_not_borrowed(self):
        book = make_book()
        self.assertFalse(book.return_book())

    def test_borrow_again_after_return(self):
        book = make_book()
        book.borrow_book()
        book.return_book()
        self.assertTrue(book.borrow_book())

    def test_sort_by_isbn(self):
        books = [make_book("9780000000003"), make_book("9780000000001"), make_book("9780000000002")]
        Book.sort_book_data(books)
        self.assertEqual([b.get_isbn() for b in books], ["9780000000001", "9780000000002", "9780000000003"])


if __name__ == "__main__":
    unittest.main()
