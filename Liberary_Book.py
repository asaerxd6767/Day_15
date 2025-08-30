class LibraryBook:
    def __init__(manage, title, author, is_borrowed = False):
        manage.title = title
        manage.author = author
        manage.is_borrowed = is_borrowed

    def borrow(book):
        if not book.is_borrowed:
            book.is_borrowed = True
            print("You borrowed this book:", book.title)
        else:
            print("Sorry, the book", book.title, "is borrowed")

    def return_book(book):
        if book.is_borrowed:
            book.is_borrowed = False
            print("You returned this book:", book.title)
        else:
            print(book.title, "was not borrowed.")
