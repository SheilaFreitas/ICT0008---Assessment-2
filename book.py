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
