class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []
        self.max_limit = 5

    def borrow_book(self, isbn):
        if len(self.borrowed_books) >= self.max_limit:
            return False, "Borrow limit reached"
        
        self.borrowed_books.append(isbn)
        return True, "Book borrowed"

    def return_book(self, isbn):
        if isbn in self.borrowed_books:
            self.borrowed_books.remove(isbn)
            return True, "Book returned"
        
        return False, "Book not found"

    def to_dict(self):
        return {
            "name": self.name,
            "member_id": self.member_id,
            "borrowed_books": self.borrowed_books
        }

    @classmethod
    def from_dict(cls, data):
        member = cls(data["name"], data["member_id"])
        member.borrowed_books = data.get("borrowed_books", [])
        return member