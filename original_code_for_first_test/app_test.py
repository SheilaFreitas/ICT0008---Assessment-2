# app_test.py - test application for the Book class (ICT0008 Assessment 3)
# It imports the class implementation and the sort function (Book.sort_book_data) from book.py.
from book import Book

passed = 0
failed = 0


def report(ok, message):
    """Prints PASS or FAIL for one test and counts it."""
    global passed, failed
    if ok:
        passed += 1
        print("  RESULT: PASS - " + message)
    else:
        failed += 1
        print("  RESULT: FAIL - " + message)


def make_book(title, author, isbn, available, date_add):
    book = Book()
    book.set_book_details(title, author, isbn, available, date_add)
    return book


# ---------------------------------------------------------------- step 2a: correct data
print("=" * 60)
print("TEST 1 - Three Book instances with CORRECT data")
print("=" * 60)
correct_data = [
    ("The Great Gatsby", "F. Scott Fitzgerald", "9780743273565", True, "2024-02-10"),
    ("To Kill a Mockingbird", "Harper Lee", "9780061120084", True, "2024-03-15"),
    ("1984", "George Orwell", "9780451524935", True, "2024-05-02"),
]
for number, data in enumerate(correct_data, start=1):
    print("Correct book " + str(number) + ":")
    try:
        book = make_book(*data)
        book.display_book_details()
        report(True, "the book was created and shown")
    except Exception as error:
        report(False, "unexpected error: " + type(error).__name__ + ": " + str(error))
    print()

# ---------------------------------------------------------------- step 2b: incorrect data
print("=" * 60)
print("TEST 2 - Three Book instances with INCORRECT data")
print("=" * 60)
incorrect_data = [
    ("Incorrect book 1 (title is a number)",
     (12345, "Jane Austen", "9780141439518", True, "2025-01-20")),
    ("Incorrect book 2 (empty author, ISBN with letters)",
     ("The Hobbit", "", "ABC-123", True, "2025-06-30")),
    ("Incorrect book 3 (availability is text, date does not exist)",
     ("Dune", "Frank Herbert", "9780441172719", "yes", "2024-13-45")),
]
for name, data in incorrect_data:
    print(name + ":")
    print("  Data given: " + repr(data))
    try:
        book = make_book(*data)
    except (TypeError, ValueError) as error:
        print("  The program refused the data: " + type(error).__name__ + ": " + str(error))
        report(True, "the incorrect data was rejected")
        print()
        continue
    # the data was accepted: try to show it
    try:
        book.display_book_details()
        report(False, "the incorrect data was accepted without any error")
    except Exception as error:
        report(False, "the incorrect data was accepted and the program crashed when showing it ("
               + type(error).__name__ + ": " + str(error) + ")")
    print()

# ---------------------------------------------------------------- step 3 and 4: arrays and sort
print("=" * 60)
print("TEST 3 - Three arrays with three books each, then sort")
print("=" * 60)
gatsby = correct_data[0]
mockingbird = correct_data[1]
orwell = correct_data[2]
arrays = [
    ("Ascending order added", [mockingbird, orwell, gatsby]),
    ("Descending order added", [gatsby, orwell, mockingbird]),
    ("Mixed order added", [orwell, mockingbird, gatsby]),
]
expected = ["9780061120084", "9780451524935", "9780743273565"]
for name, rows in arrays:
    books = [make_book(*row) for row in rows]
    print(name + ":")
    print("  Before sort: " + ", ".join(book.get_isbn() for book in books))
    Book.sort_book_data(books)
    result = [book.get_isbn() for book in books]
    print("  After sort:  " + ", ".join(result))
    report(result == expected, "the books are in ascending ISBN order")
    print()

# ---------------------------------------------------------------- summary
print("=" * 60)
print("SUMMARY: " + str(passed) + " passed, " + str(failed) + " failed, " + str(passed + failed) + " tests")
print("=" * 60)
