"""
book.py
Defines the Book class used by the Library Management System.
"""

class Book:
    def __init__(self, book_id, title, author, total_copies=1):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def is_available(self):
        return self.available_copies > 0

    def issue_copy(self):
        if self.is_available():
            self.available_copies -= 1
            return True
        return False

    def return_copy(self):
        if self.available_copies < self.total_copies:
            self.available_copies += 1
            return True
        return False

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "total_copies": self.total_copies,
            "available_copies": self.available_copies,
        }

    @staticmethod
    def from_dict(data):
        book = Book(data["book_id"], data["title"], data["author"], data["total_copies"])
        book.available_copies = data["available_copies"]
        return book

    def __str__(self):
        return (f"[{self.book_id}] '{self.title}' by {self.author} "
                f"— {self.available_copies}/{self.total_copies} available")
