from library_system.library import Library
from library_system.book import Book
from library_system.member import Member

def menu():
    lib = Library()
    lib.load_data()

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. View Books")
        print("6. Save & Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            book = Book(title, author, isbn)
            lib.add_book(book)

        elif choice == "2":
            name = input("Name: ")
            mid = input("Member ID: ")
            lib.register_member(Member(name, mid))

        elif choice == "3":
            mid = input("Member ID: ")
            isbn = input("ISBN: ")
            print(lib.borrow_book(mid, isbn))

        elif choice == "4":
            mid = input("Member ID: ")
            isbn = input("ISBN: ")
            print(lib.return_book(mid, isbn))

        elif choice == "5":
            for book in lib.books.values():
                print(book)

        elif choice == "6":
            lib.save_data()
            break

if __name__ == "__main__":
    menu()