from datetime import datetime, timedelta


class Book:
    """Represents a book in the library"""

    def __init__(self, title, author, isbn, year=None):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year

        self.available = True
        self.borrowed_by = None
        self.due_date = None
        self.date_added = datetime.now().strftime('%Y-%m-%d')

    # ------------------ BORROW ------------------

    def check_out(self, member_id, loan_period=14):
        if not self.available:
            return False, "❌ Book already issued"

        self.available = False
        self.borrowed_by = member_id
        self.due_date = (datetime.now() + timedelta(days=loan_period)).strftime('%Y-%m-%d')

        return True, f"✅ Issued! Due date: {self.due_date}"

    # ------------------ RETURN ------------------

    def return_book(self):
        if self.available:
            return False, "❌ Book already in library"

        was_overdue = self.is_overdue()

        self.available = True
        self.borrowed_by = None
        self.due_date = None

        if was_overdue:
            return True, "⚠ Returned (was overdue)"

        return True, "✅ Returned successfully"

    # ------------------ OVERDUE ------------------

    def is_overdue(self):
        if self.due_date and not self.available:
            due_date = datetime.strptime(self.due_date, '%Y-%m-%d')
            return datetime.now() > due_date
        return False

    def days_overdue(self):
        if self.is_overdue():
            due_date = datetime.strptime(self.due_date, '%Y-%m-%d')
            return (datetime.now() - due_date).days
        return 0

    # ------------------ FILE SUPPORT ------------------

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "year": self.year,
            "available": self.available,
            "borrowed_by": self.borrowed_by,
            "due_date": self.due_date,
            "date_added": self.date_added
        }

    @classmethod
    def from_dict(cls, data):
        book = cls(
            data["title"],
            data["author"],
            data["isbn"],
            data.get("year")
        )

        book.available = data["available"]
        book.borrowed_by = data.get("borrowed_by")
        book.due_date = data.get("due_date")
        book.date_added = data.get("date_added")

        return book

    # ------------------ PRINT ------------------

    def __str__(self):
        if self.available:
            status = "✅ Available"
        else:
            status = f"❌ Borrowed (Due: {self.due_date})"

        return f"{self.title} by {self.author} [{self.isbn}] - {status}"