# ==================== ( Imported assignment files ) ====================
from Liberary_Book import LibraryBook
from Valid_Email import Email_Check as email
from Employee_Management import EmployeeManage as manage

# ==================== ( 1: Library Management System ) ====================
print("================= (1) =================")

title1 = "Learning Programming"
author1 = "I don't know"

book1 = LibraryBook(title1, author1)

book1.borrow()   # Borrowed
book1.borrow()   # Cannot borrow again

book1.return_book()  # returned book
book1.borrow()       # I can borrow the book

title2 = "Harry Potter"
author2 = "I don't know"
book2 = LibraryBook(title2, author2, True)

book2.borrow()          # Cannot borrow
book2.return_book()     # Returned book
book2.borrow()          # I can borrow

# ==================== ( 2: Email Validator System ) ====================
print("================= (2) =================")

Emails_List = [
    "Asser@minia.edu.com",
    "hello@doctor.com",
    "Nono123gmail.com",
    "This_Works@gmail.com",
    "This_Not@gmail.edu",
    ]

for name in Emails_List:
    if email.is_valid(name):
        print(name, "Is valid.")

# ==================== ( 3: Email Validator System ) ====================
print("================= (3) =================")

Asser = manage.Manager("Asser", 20000)
Mohammed = manage.Employee("Mohammed", 1000)
Youssef = manage.Developer("Youssef", 999)

print(Asser.get_role())
print(Mohammed.get_role())
print(Youssef.get_role())