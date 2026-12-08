# book.py - Book class for the community library system (ICT0008 Assessment 2, updated in Assessment 3)
from datetime import datetime


class Book:
    def __init__(self):
        # protected attributes (one underscore): the subclasses HardcopyBook and EBook can use them
        self._title = ""
        self._author = ""
        self._isbn = ""
        self._available = True      # True = can be borrowed, False = already borrowed
        self._date_add = ""         # date the library bought the book (YYYY-MM-DD)

    def set_book_details(self, title, author, isbn, available, date_add):
        """Checks the values and assigns them to the attributes.
        Raises TypeError for a wrong data type and ValueError for wrong information."""
        # Assessment 3 fix: validation added after testing found that wrong data was accepted
        if not isinstance(title, str):
            raise TypeError("Title must be text (str)")
        if not isinstance(author, str):
            raise TypeError("Author must be text (str)")
        if not isinstance(isbn, str):
            raise TypeError("ISBN must be text (str)")
        if not isinstance(available, bool):
            raise TypeError("Availability must be True or False (bool)")
        if not isinstance(date_add, str):
            raise TypeError("Date added must be text (str) in the format YYYY-MM-DD")
        if title.strip() == "":
            raise ValueError("Title cannot be empty")
        if author.strip() == "":
            raise ValueError("Author cannot be empty")
        if not (isbn.isdigit() and len(isbn) in (10, 13)):
            raise ValueError("ISBN must have 10 or 13 digits")
        try:
            datetime.strptime(date_add, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date added must be a real date in the format YYYY-MM-DD")
        self._title = title
        self._author = author
        self._isbn = isbn
        self._available = available
        self._date_add = date_add

    def get_isbn(self):
        """Getter used by the main program (the ISBN is protected)."""
        return self._isbn

    def display_book_details(self):
        """Prints the book details."""
        print("Title:        " + self._title)
        print("Author:       " + self._author)
        print("ISBN:         " + self._isbn)
        print("Date added:   " + self._date_add)
        if self._available:
            print("Availability: Available")
        else:
            print("Availability: Borrowed")

    def borrow_book(self):
        """Marks the book as borrowed. Returns True if it worked."""
        if self._available:
            self._available = False
            return True
        return False                 # already borrowed

    def return_book(self):
        """Marks the book as available again. Returns True if it worked."""
        if not self._available:
            self._available = True
            return True
        return False                 # it was not borrowed

    @staticmethod
    def sort_book_data(books):
        """Sorts a list of books by ISBN (insertion sort)."""
        for i in range(1, len(books)):
            key = books[i]
            j = i - 1
            while j >= 0 and books[j].get_isbn() > key.get_isbn():
                books[j + 1] = books[j]
                j -= 1
            books[j + 1] = key
