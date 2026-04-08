import json
from library_system.book import Book
from library_system.member import Member


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    # ------------------ BASIC FUNCTIONS ------------------

    def add_book(self, book):
        self.books[book.isbn] = book

    def register_member(self, member):
        self.members[member.member_id] = member

    def find_book(self, isbn):
        return self.books.get(isbn)

    def find_member(self, member_id):
        return self.members.get(member_id)

    # ------------------ BORROW / RETURN ------------------

    def borrow_book(self, member_id, isbn):
        member = self.find_member(member_id)
        book = self.find_book(isbn)

        if not member or not book:
            return "Member or Book not found"

        success, msg = book.check_out(member_id)
        if success:
            member.borrow_book(isbn)

        return msg

    def return_book(self, member_id, isbn):
        member = self.find_member(member_id)
        book = self.find_book(isbn)

        if not member or not book:
            return "Error"

        success, msg = book.return_book()
        if success:
            member.return_book(isbn)

        return msg

    # ------------------ SEARCH ------------------

    def search_books(self, keyword, search_type="title"):
        results = []

        for book in self.books.values():
            if search_type == "title" and keyword.lower() in book.title.lower():
                results.append(book)
            elif search_type == "author" and keyword.lower() in book.author.lower():
                results.append(book)
            elif search_type == "isbn" and keyword == book.isbn:
                results.append(book)

        return results

    # ------------------ OVERDUE + FINE ------------------

    def get_overdue_books(self):
        return [b for b in self.books.values() if b.is_overdue()]

    def calculate_fine(self, book, rate=5):
        days = book.days_overdue()
        return days * rate

    # ------------------ STATISTICS ------------------

    def get_statistics(self):
        total = len(self.books)
        available = len([b for b in self.books.values() if b.available])
        borrowed = total - available

        return {
            "total": total,
            "available": available,
            "borrowed": borrowed
        }

    # ------------------ FILE HANDLING ------------------

    def save_data(self):
        with open("data/books.json", "w") as f:
            json.dump({k: v.to_dict() for k, v in self.books.items()}, f)

        with open("data/members.json", "w") as f:
            json.dump({k: v.to_dict() for k, v in self.members.items()}, f)

    def load_data(self):
        try:
            with open("data/books.json", "r") as f:
                data = json.load(f)
                self.books = {k: Book.from_dict(v) for k, v in data.items()}
        except:
            pass

        try:
            with open("data/members.json", "r") as f:
                data = json.load(f)
                self.members = {k: Member.from_dict(v) for k, v in data.items()}
        except:
            pass