# book_types.py - Phase 2: Hardcopy books and e-books (ICT0008 Assessment 2)
# Both classes inherit from Book, so title, author, ISBN, availability and date added
# are not repeated here.
from datetime import date

from book import Book


class HardcopyBook(Book):
    """A paper book. It adds the shelf number."""

    def __init__(self):
        super().__init__()                 # set up the attributes of Book
        self._shelf_number = ""

    def set_shelf_number(self, shelf_number):
        """Assigns the shelf number."""
        self._shelf_number = shelf_number

    def display_book_details(self):
        """Shows the Book details and then the shelf number."""
        super().display_book_details()
        print("Shelf number: " + self._shelf_number)


class EBook(Book):
    """An e-book. It adds the end-of-license date."""

    def __init__(self):
        super().__init__()
        self._license_end_date = ""        # format YYYY-MM-DD

    def set_license_end_date(self, license_end_date):
        """Assigns the end-of-license date (YYYY-MM-DD)."""
        self._license_end_date = license_end_date

    def is_license_valid(self, today=None):
        """Returns True if the license has not ended yet."""
        if today is None:
            today = date.today()
        return today <= date.fromisoformat(self._license_end_date)

    def display_book_details(self):
        """Shows the Book details and then the end-of-license date."""
        super().display_book_details()
        print("License ends: " + self._license_end_date)
