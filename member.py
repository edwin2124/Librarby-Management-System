"""
member.py
Defines the Member class used by the Library Management System.
"""

class Member:
    def __init__(self, member_id, name, email=""):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowed_books = []  # list of book_ids currently held

    def borrow(self, book_id):
        self.borrowed_books.append(book_id)

    def give_back(self, book_id):
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)
            return True
        return False

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email,
            "borrowed_books": self.borrowed_books,
        }

    @staticmethod
    def from_dict(data):
        member = Member(data["member_id"], data["name"], data.get("email", ""))
        member.borrowed_books = data.get("borrowed_books", [])
        return member

    def __str__(self):
        return f"[{self.member_id}] {self.name} ({self.email}) — {len(self.borrowed_books)} book(s) borrowed"
