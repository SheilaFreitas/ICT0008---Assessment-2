# book.py - Book class for the community library system (ICT0008 Assessment 2)


class Book:
    def __init__(self):
        # private attributes (the double underscore hides them from outside code)
        self.__title = ""
        self.__author = ""
        self.__isbn = ""
        self.__available = True      # True = can be borrowed, False = already borrowed
        self.__date_add = ""         # date the library bought the book (YYYY-MM-DD)

    def set_book_details(self, title, author, isbn, available, date_add):
        """Assigns values to the attributes."""
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__available = available
        self.__date_add = date_add

    def get_isbn(self):
        """Getter used by the main program (the ISBN is private)."""
        return self.__isbn

    def display_book_details(self):
        """Prints the book details."""
        print("Title:        " + self.__title)
        print("Author:       " + self.__author)
        print("ISBN:         " + self.__isbn)
        print("Date added:   " + self.__date_add)
        if self.__available:
            print("Availability: Available")
        else:
            print("Availability: Borrowed")

    def borrow_book(self):
        """Marks the book as borrowed. Returns True if it worked."""
        if self.__available:
            self.__available = False
            return True
        return False                 # already borrowed

    def return_book(self):
        """Marks the book as available again. Returns True if it worked."""
        if not self.__available:
            self.__available = True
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
