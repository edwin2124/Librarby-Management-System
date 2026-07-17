"""
library.py
Core Library class that manages books, members, and borrowing records.
Handles issue/return logic, search, and JSON-based persistence.
"""

import json
import os
from datetime import datetime, timedelta

from book import Book
from member import Member

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
BOOKS_FILE = os.path.join(DATA_DIR, "books.json")
MEMBERS_FILE = os.path.join(DATA_DIR, "members.json")
RECORDS_FILE = os.path.join(DATA_DIR, "borrow_records.json")

LOAN_PERIOD_DAYS = 14


class Library:
    def __init__(self):
        self.books = {}      # book_id -> Book
        self.members = {}    # member_id -> Member
        self.records = []    # list of borrow record dicts
        os.makedirs(DATA_DIR, exist_ok=True)
        self.load_data()

    # ---------- Persistence ----------
    def load_data(self):
        if os.path.exists(BOOKS_FILE):
            with open(BOOKS_FILE, "r") as f:
                for data in json.load(f):
                    b = Book.from_dict(data)
                    self.books[b.book_id] = b

        if os.path.exists(MEMBERS_FILE):
            with open(MEMBERS_FILE, "r") as f:
                for data in json.load(f):
                    m = Member.from_dict(data)
                    self.members[m.member_id] = m

        if os.path.exists(RECORDS_FILE):
            with open(RECORDS_FILE, "r") as f:
                self.records = json.load(f)

    def save_data(self):
        with open(BOOKS_FILE, "w") as f:
            json.dump([b.to_dict() for b in self.books.values()], f, indent=2)
        with open(MEMBERS_FILE, "w") as f:
            json.dump([m.to_dict() for m in self.members.values()], f, indent=2)
        with open(RECORDS_FILE, "w") as f:
            json.dump(self.records, f, indent=2)

    # ---------- Book management ----------
    def add_book(self, title, author, copies=1):
        book_id = f"B{len(self.books) + 1:04d}"
        while book_id in self.books:
            book_id = f"B{int(book_id[1:]) + 1:04d}"
        book = Book(book_id, title, author, copies)
        self.books[book_id] = book
        self.save_data()
        return book

    def list_books(self):
        return list(self.books.values())

    # ---------- Member management ----------
    def add_member(self, name, email=""):
        member_id = f"M{len(self.members) + 1:04d}"
        while member_id in self.members:
            member_id = f"M{int(member_id[1:]) + 1:04d}"
        member = Member(member_id, name, email)
        self.members[member_id] = member
        self.save_data()
        return member

    def list_members(self):
        return list(self.members.values())

    # ---------- Issue / Return ----------
    def issue_book(self, book_id, member_id):
        book = self.books.get(book_id)
        member = self.members.get(member_id)

        if not book:
            return False, "Book ID not found."
        if not member:
            return False, "Member ID not found."
        if not book.is_available():
            return False, f"No available copies of '{book.title}'."
        if book_id in member.borrowed_books:
            return False, f"{member.name} already has this book."

        book.issue_copy()
        member.borrow(book_id)

        issue_date = datetime.now()
        due_date = issue_date + timedelta(days=LOAN_PERIOD_DAYS)
        self.records.append({
            "book_id": book_id,
            "member_id": member_id,
            "issue_date": issue_date.isoformat(),
            "due_date": due_date.isoformat(),
            "return_date": None,
        })
        self.save_data()
        return True, f"'{book.title}' issued to {member.name}. Due on {due_date.date()}."

    def return_book(self, book_id, member_id):
        book = self.books.get(book_id)
        member = self.members.get(member_id)

        if not book:
            return False, "Book ID not found."
        if not member:
            return False, "Member ID not found."
        if book_id not in member.borrowed_books:
            return False, f"{member.name} has not borrowed this book."

        book.return_copy()
        member.give_back(book_id)

        # close the most recent open record for this book/member
        for record in reversed(self.records):
            if (record["book_id"] == book_id and
                    record["member_id"] == member_id and
                    record["return_date"] is None):
                record["return_date"] = datetime.now().isoformat()
                break

        self.save_data()
        return True, f"'{book.title}' returned by {member.name}."

    # ---------- Search ----------
    def search_by_title(self, keyword):
        keyword = keyword.lower()
        return [b for b in self.books.values() if keyword in b.title.lower()]

    def search_by_author(self, keyword):
        keyword = keyword.lower()
        return [b for b in self.books.values() if keyword in b.author.lower()]

    def overdue_records(self):
        now = datetime.now()
        overdue = []
        for record in self.records:
            if record["return_date"] is None:
                due = datetime.fromisoformat(record["due_date"])
                if now > due:
                    overdue.append(record)
        return overdue
