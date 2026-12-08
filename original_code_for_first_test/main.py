# main.py - library application (ICT0008 Assessment 2)
from book import Book


def main():
    # create the list with 5 books
    library = []
    data = [
        ("The Great Gatsby", "F. Scott Fitzgerald", "9780743273565", "2024-02-10"),
        ("To Kill a Mockingbird", "Harper Lee", "9780061120084", "2024-03-15"),
        ("1984", "George Orwell", "9780451524935", "2024-05-02"),
        ("Pride and Prejudice", "Jane Austen", "9780141439518", "2025-01-20"),
        ("The Hobbit", "J. R. R. Tolkien", "9780547928227", "2025-06-30"),
    ]
    for title, author, isbn, date_add in data:
        book = Book()
        book.set_book_details(title, author, isbn, True, date_add)
        library.append(book)

    Book.sort_book_data(library)    # sort the books by ISBN

    print("=== Community Library - Book List (sorted by ISBN) ===")
    print()
    for book in library:
        book.display_book_details()
        print()

    while True:
        isbn = input("Enter the ISBN of the book to borrow (0 to exit): ").strip()
        if isbn == "0":
            break

        found = False
        for book in library:
            if book.get_isbn() == isbn:
                found = True
                if book.borrow_book():
                    print("Success: the book has been borrowed.")
                    book.display_book_details()
                else:
                    print("Error: this book is not available (already borrowed).")
                break
        if not found:
            print("Error: no book found with that ISBN.")
        print()

    print("Goodbye!")


if __name__ == "__main__":
    main()
