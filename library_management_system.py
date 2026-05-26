from abc import ABC, abstractmethod


class BookNotFoundException(Exception):
    def __init__(self, book_id):
        super().__init__(f"Book with ID {book_id} not found.")


class BookAlreadyIssuedException(Exception):
    def __init__(self, book_id):
        super().__init__(f"Book with ID {book_id} is already issued.")


class StudentNotFoundException(Exception):
    def __init__(self, student_id):
        super().__init__(f"Student with ID {student_id} not found.")


class BorrowLimitExceededException(Exception):
    def __init__(self, name):
        super().__init__(f"Student '{name}' has already borrowed 3 books.")


class BookNotBorrowedByStudentException(Exception):
    def __init__(self, name, book_id):
        super().__init__(f"Student '{name}' has not borrowed Book ID {book_id}.")


class InvalidIDException(Exception):
    def __init__(self, value):
        super().__init__(f"Invalid ID: '{value}'. Must be a positive integer.")


class Book:
    def __init__(self, book_id, book_name, author_name):
        self.__book_id = book_id
        self.__book_name = book_name
        self.__author_name = author_name
        self.__is_available = True

    def get_book_id(self):
        return self.__book_id

    def get_book_name(self):
        return self.__book_name

    def get_author_name(self):
        return self.__author_name

    def is_available(self):
        return self.__is_available

    def set_book_name(self, name):
        self.__book_name = name

    def set_author_name(self, author):
        self.__author_name = author

    def set_availability(self, status):
        self.__is_available = status

    def display_details(self):
        status = "Available" if self.__is_available else "Issued"
        print(f"  Book ID : {self.__book_id}")
        print(f"  Name    : {self.__book_name}")
        print(f"  Author  : {self.__author_name}")
        print(f"  Status  : {status}")

    def __str__(self):
        status = "Available" if self.__is_available else "Issued"
        return f"[{self.__book_id}] {self.__book_name} by {self.__author_name} - {status}"


class Person:
    def __init__(self, person_id, name):
        self._id = person_id
        self._name = name

    def get_id(self):
        return self._id

    def get_name(self):
        return self._name

    def set_name(self, name):
        self._name = name

    def display_details(self):
        print(f"  ID   : {self._id}")
        print(f"  Name : {self._name}")


class Student(Person):
    MAX_BORROW_LIMIT = 3

    def __init__(self, student_id, name, department):
        super().__init__(student_id, name)
        self.__department = department
        self.__borrowed_books = []

    def get_department(self):
        return self.__department

    def get_borrowed_books(self):
        return list(self.__borrowed_books)

    def set_department(self, department):
        self.__department = department

    def borrow_book(self, book):
        if len(self.__borrowed_books) >= Student.MAX_BORROW_LIMIT:
            raise BorrowLimitExceededException(self._name)
        if not book.is_available():
            raise BookAlreadyIssuedException(book.get_book_id())
        self.__borrowed_books.append(book)
        book.set_availability(False)

    def return_book(self, book_id):
        for book in self.__borrowed_books:
            if book.get_book_id() == book_id:
                self.__borrowed_books.remove(book)
                book.set_availability(True)
                return book
        raise BookNotBorrowedByStudentException(self._name, book_id)

    def display_details(self):
        print(f"  Student ID   : {self._id}")
        print(f"  Student Name : {self._name}")
        print(f"  Department   : {self.__department}")
        if self.__borrowed_books:
            print(f"  Borrowed Books ({len(self.__borrowed_books)}/{Student.MAX_BORROW_LIMIT}):")
            for book in self.__borrowed_books:
                print(f"    - {book}")
        else:
            print(f"  Borrowed Books : None")


class Librarian(Person):
    def __init__(self, librarian_id, name):
        super().__init__(librarian_id, name)

    def display_details(self):
        print(f"  Librarian ID   : {self._id}")
        print(f"  Librarian Name : {self._name}")
        print(f"  Role           : Library Administrator")


class LibraryOperations(ABC):
    @abstractmethod
    def issue_book(self, book_id, student_id):
        pass

    @abstractmethod
    def return_book(self, book_id, student_id):
        pass


class Library(LibraryOperations):
    def __init__(self):
        self.__books = {}
        self.__students = {}
        self.__librarian = Librarian(1, "Admin Librarian")

    def get_librarian(self):
        return self.__librarian

    def add_book(self, book_id, book_name, author_name):
        if book_id in self.__books:
            print(f"\n  Book with ID {book_id} already exists.")
            return
        self.__books[book_id] = Book(book_id, book_name, author_name)
        print(f"\n  Book '{book_name}' added successfully.")

    def view_all_books(self):
        if not self.__books:
            print("\n  No books in the library.")
            return
        print(f"\n  {'='*40}")
        print(f"  {'ALL BOOKS':^40}")
        print(f"  {'='*40}")
        for book in self.__books.values():
            print(f"  {'-'*40}")
            book.display_details()
        print(f"  {'-'*40}")
        print(f"  Total: {len(self.__books)}")

    def find_book(self, book_id):
        if book_id not in self.__books:
            raise BookNotFoundException(book_id)
        return self.__books[book_id]

    def add_student(self, student_id, name, department):
        if student_id in self.__students:
            print(f"\n  Student with ID {student_id} already exists.")
            return
        self.__students[student_id] = Student(student_id, name, department)
        print(f"\n  Student '{name}' added successfully.")

    def find_student(self, student_id):
        if student_id not in self.__students:
            raise StudentNotFoundException(student_id)
        return self.__students[student_id]

    def view_student_details(self, student_id):
        student = self.find_student(student_id)
        print(f"\n  {'='*40}")
        student.display_details()
        print(f"  {'='*40}")

    def issue_book(self, book_id, student_id):
        book = self.find_book(book_id)
        student = self.find_student(student_id)
        student.borrow_book(book)
        print(f"\n  Book '{book.get_book_name()}' issued to '{student.get_name()}'.")

    def return_book(self, book_id, student_id):
        self.find_book(book_id)
        student = self.find_student(student_id)
        returned = student.return_book(book_id)
        print(f"\n  Book '{returned.get_book_name()}' returned by '{student.get_name()}'.")


def get_valid_id(prompt):
    raw = input(prompt).strip()
    try:
        value = int(raw)
        if value <= 0:
            raise InvalidIDException(raw)
        return value
    except ValueError:
        raise InvalidIDException(raw)


def display_menu():
    print("\n" + "=" * 40)
    print("    LIBRARY MANAGEMENT SYSTEM")
    print("=" * 40)
    print("  1. Add Book")
    print("  2. View All Books")
    print("  3. Add Student")
    print("  4. Issue Book")
    print("  5. Return Book")
    print("  6. View Student Details")
    print("  7. View Librarian Details")
    print("  8. Exit")
    print("=" * 40)


def main():
    library = Library()

    while True:
        display_menu()
        choice = input("  Enter choice (1-8): ").strip()

        try:
            if choice == "1":
                print("\n  --- Add Book ---")
                book_id = get_valid_id("  Enter Book ID: ")
                book_name = input("  Enter Book Name: ").strip()
                if not book_name:
                    print("\n  Book name cannot be empty.")
                    continue
                author_name = input("  Enter Author Name: ").strip()
                if not author_name:
                    print("\n  Author name cannot be empty.")
                    continue
                library.add_book(book_id, book_name, author_name)

            elif choice == "2":
                library.view_all_books()

            elif choice == "3":
                print("\n  --- Add Student ---")
                student_id = get_valid_id("  Enter Student ID: ")
                name = input("  Enter Student Name: ").strip()
                if not name:
                    print("\n  Student name cannot be empty.")
                    continue
                dept = input("  Enter Department: ").strip()
                if not dept:
                    print("\n  Department cannot be empty.")
                    continue
                library.add_student(student_id, name, dept)

            elif choice == "4":
                print("\n  --- Issue Book ---")
                book_id = get_valid_id("  Enter Book ID: ")
                student_id = get_valid_id("  Enter Student ID: ")
                library.issue_book(book_id, student_id)

            elif choice == "5":
                print("\n  --- Return Book ---")
                book_id = get_valid_id("  Enter Book ID: ")
                student_id = get_valid_id("  Enter Student ID: ")
                library.return_book(book_id, student_id)

            elif choice == "6":
                print("\n  --- Student Details ---")
                student_id = get_valid_id("  Enter Student ID: ")
                library.view_student_details(student_id)

            elif choice == "7":
                print(f"\n  {'='*40}")
                library.get_librarian().display_details()
                print(f"  {'='*40}")

            elif choice == "8":
                print("\n  Goodbye!")
                break

            else:
                print("\n  Invalid choice.")

        except (BookNotFoundException, BookAlreadyIssuedException,
                StudentNotFoundException, BorrowLimitExceededException,
                BookNotBorrowedByStudentException, InvalidIDException) as e:
            print(f"\n  Error: {e}")
        except KeyboardInterrupt:
            print("\n\n  Program interrupted. Goodbye!")
            break


if __name__ == "__main__":
    main()
