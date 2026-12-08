# book.py - Book class for the community library system (ICT0008 Assessment 2)


class Book:
    def __init__(self):
        # protected attributes (one underscore): the subclasses HardcopyBook and EBook can use them
        self._title = ""
        self._author = ""
        self._isbn = ""
        self._available = True      # True = can be borrowed, False = already borrowed
        self._date_add = ""         # date the library bought the book (YYYY-MM-DD)

    def set_book_details(self, title, author, isbn, available, date_add):
        """Assigns values to the attributes."""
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
