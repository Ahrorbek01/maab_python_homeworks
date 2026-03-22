
# =====================================
# TASK 1: LIBRARY MANAGEMENT SYSTEM
# =====================================

class BookNotFoundException(Exception):
    pass


class BookAlreadyBorrowedException(Exception):
    pass


class MemberLimitExceededException(Exception):
    pass


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
        self.limit = 3


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        self.books[book.title] = book

    def add_member(self, member):
        self.members[member.name] = member

    def borrow_book(self, member_name, book_title):
        if book_title not in self.books:
            raise BookNotFoundException("Book not found.")

        book = self.books[book_title]
        member = self.members[member_name]

        if book.is_borrowed:
            raise BookAlreadyBorrowedException("Book already borrowed.")

        if len(member.borrowed_books) >= member.limit:
            raise MemberLimitExceededException("Borrow limit exceeded.")

        book.is_borrowed = True
        member.borrowed_books.append(book_title)
        print(f"{member_name} borrowed '{book_title}'")

    def return_book(self, member_name, book_title):
        book = self.books[book_title]
        member = self.members[member_name]

        if book_title in member.borrowed_books:
            member.borrowed_books.remove(book_title)
            book.is_borrowed = False
            print(f"{member_name} returned '{book_title}'")


def demo_library():
    print("\n--- LIBRARY DEMO ---")
    lib = Library()

    lib.add_book(Book("Python Basics", "John Doe"))
    lib.add_book(Book("Math 101", "Jane Smith"))

    lib.add_member(Member("Alice"))

    try:
        lib.borrow_book("Alice", "Python Basics")
        lib.borrow_book("Alice", "Math 101")
        lib.return_book("Alice", "Python Basics")
    except Exception as e:
        print("Error:", e)


# =====================================
# TASK 2: STUDENT GRADES MANAGEMENT (CSV)
# =====================================

import csv


def grades_task():
    print("\n--- GRADES TASK ---")

    with open("grades.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Subject", "Grade"])
        writer.writerow(["Alice", "Math", 85])
        writer.writerow(["Bob", "Science", 78])
        writer.writerow(["Carol", "Math", 92])
        writer.writerow(["Dave", "History", 74])

    subject_total = {}
    subject_count = {}

    with open("grades.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            subject = row["Subject"]
            grade = float(row["Grade"])

            subject_total[subject] = subject_total.get(subject, 0) + grade
            subject_count[subject] = subject_count.get(subject, 0) + 1

    with open("average_grades.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Subject", "Average Grade"])

        for subject in subject_total:
            average = subject_total[subject] / subject_count[subject]
            writer.writerow([subject, average])
            print(subject, "average =", average)


# =====================================
# MAIN
# =====================================

if __name__ == "__main__":
    demo_library()
    grades_task()
