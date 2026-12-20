from datetime import date



class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("Invalid ISBN! Enter 13 digits.")

        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13

    def display(self):
        status = "Available" if self.available else "Issued"
        print(self.isbn, "|", self.title, "|",
              self.author, "|", status)



class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0

    def display(self):
        print("\nMember ID:", self.member_id)
        print("Name:", self.name)
        print("Borrowed Books:", self.borrowed_books)
        print("Fine Balance: Rs.", self.fine_balance)


class Library:
    DEFAULT_LOAN_DAYS = 14
    MAX_BOOKS = 3
    FINE_PER_DAY = 5

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            print("Loan days must be positive.")
            return
        cls.DEFAULT_LOAN_DAYS = days
        print("Default loan period updated to", days, "days.")

    def add_book(self, book):
        if book.isbn in self.catalog:
            print("Book already exists.")
            return

        self.catalog[book.isbn] = book
        print("Book added successfully.")

    def add_member(self, member):
        if member.member_id in self.members:
            print("Member already exists.")
            return

        self.members[member.member_id] = member
        print("Member registered successfully.")

    def search_book(self, keyword):
        found = False

        for book in self.catalog.values():
            if (keyword.lower() in book.title.lower()
                    or keyword.lower() in book.author.lower()):
                book.display()
                found = True

        if not found:
            print("No matching book found.")

    def issue_book(self, isbn, member_id):
        if isbn not in self.catalog:
            print("Book not found.")
            return

        if member_id not in self.members:
            print("Member not found.")
            return

        book = self.catalog[isbn]
        member = self.members[member_id]

        if not book.available:
            print("Error: Book is not available.")
            return

        if len(member.borrowed_books) >= self.MAX_BOOKS:
            print("Error: Borrowing limit reached.")
            return

        book.available = False
        member.borrowed_books.append(isbn)

        issue_date = date.today()
        self.transactions.append(
            f"{issue_date}: {member.name} issued {book.title}"
        )

        print("Book issued successfully!")
        print("Return within", self.DEFAULT_LOAN_DAYS, "days.")

    def return_book(self, isbn, member_id, late_days=0):
        if member_id not in self.members:
            print("Member not found.")
            return

        if isbn not in self.catalog:
            print("Book not found.")
            return

        member = self.members[member_id]
        book = self.catalog[isbn]

        if isbn not in member.borrowed_books:
            print("This member has not borrowed this book.")
            return

        fine = max(0, late_days) * self.FINE_PER_DAY
        member.fine_balance += fine

        member.borrowed_books.remove(isbn)
        book.available = True

        self.transactions.append(
            f"{date.today()}: {member.name} returned {book.title}"
        )

        print("Book returned successfully.")
        print("Late days:", max(0, late_days))
        print("Fine charged: Rs.", fine)

    def show_books(self):
        print("\n--- Library Catalog ---")

        if not self.catalog:
            print("No books in library.")
            return

        for book in self.catalog.values():
            book.display()

    def show_transactions(self):
        print("\n--- Transaction History ---")

        if not self.transactions:
            print("No transactions yet.")
            return

        for transaction in self.transactions:
            print(transaction)


def main():
    library = Library()

    
    library.add_book(
        Book("9780133970777", "Python Programming", "John Smith")
    )
    library.add_book(
        Book("9780132350884", "Java Basics", "James Gosling")
    )
    library.add_book(
        Book("9780262033848", "Data Structures", "Thomas Cormen")
    )
    library.add_book(
        Book("9780131103627", "C Programming", "Dennis Ritchie")
    )

    
    library.add_member(Member("M101", "Rahul"))
    library.add_member(Member("M102", "Priya"))

    while True:
        print("\n========== LIBRARY MENU ==========")
        print("1. Display all books")
        print("2. Search book")
        print("3. Issue book")
        print("4. Return book")
        print("5. Display member details")
        print("6. Display transaction history")
        print("7. Change default loan days")
        print("8. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                library.show_books()

            elif choice == "2":
                keyword = input("Enter title or author: ")
                library.search_book(keyword)

            elif choice == "3":
                isbn = input("Enter ISBN: ")
                member_id = input("Enter Member ID: ")
                library.issue_book(isbn, member_id)

            elif choice == "4":
                isbn = input("Enter ISBN: ")
                member_id = input("Enter Member ID: ")
                late_days = int(input("Enter late days (0 if on time): "))
                library.return_book(isbn, member_id, late_days)

            elif choice == "5":
                member_id = input("Enter Member ID: ")

                if member_id in library.members:
                    library.members[member_id].display()
                else:
                    print("Member not found.")

            elif choice == "6":
                library.show_transactions()

            elif choice == "7":
                days = int(input("Enter new loan period: "))
                library.set_loan_days(days)

            elif choice == "8":
                print("Thank you for using Library System!")
                break

            else:
                print("Invalid choice. Try again.")

        except ValueError as error:
            print("Input Error:", error)


if __name__ == "__main__":
    main()
