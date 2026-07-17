# Library Management System

A simple, object-oriented Library Management System built in Python. Manages books, members, and borrowing records with persistent JSON storage — no database setup required.

## Features

- **Book management** — add books with title, author, and number of copies
- **Member management** — register members with name and email
- **Issue / Return** — track who has which book, with due dates (14-day loan period)
- **Search** — find books by title or author (partial, case-insensitive match)
- **Overdue tracking** — list books that are past their due date
- **Persistence** — all data is saved to JSON files in the `data/` folder, so it survives between runs

## Project Structure

```
library_management_system/
├── book.py           # Book class
├── member.py          # Member class
├── library.py         # Library class (core logic + persistence)
├── main.py            # CLI entry point
├── data/              # Auto-created folder for JSON data storage
│   ├── books.json
│   ├── members.json
│   └── borrow_records.json
└── README.md
```

## Requirements

- Python 3.7+
- No external dependencies (uses only the standard library)

## How to Run

```bash
cd library_management_system
python main.py
```

You'll see a menu-driven interface:

```
==================== LIBRARY MANAGEMENT SYSTEM ====================
1.  Add Book
2.  Add Member
3.  Issue Book
4.  Return Book
5.  Search by Title
6.  Search by Author
7.  List All Books
8.  List All Members
9.  Show Overdue Books
0.  Exit
=====================================================================
```

## Example Usage

1. Choose **1** to add a book (e.g., "Clean Code" by "Robert C. Martin", 3 copies).
2. Choose **2** to add a member (e.g., "Edwin Anto").
3. Choose **3** to issue a book — enter the Book ID (e.g., `B0001`) and Member ID (e.g., `M0001`).
4. Choose **4** to return a book when it comes back.
5. Choose **5** or **6** to search books by title or author keyword.

## Design Notes

- `Book` and `Member` are plain data classes with `to_dict` / `from_dict` methods for JSON serialization.
- `Library` is the central controller — it owns all books, members, and borrow records, and enforces business rules (e.g., can't issue a book with zero available copies, can't return a book you didn't borrow).
- Data is saved after every mutating operation, so there's no explicit "save" step needed.
- Each borrow record stores `issue_date`, `due_date`, and `return_date` (null while still checked out), which powers the overdue report.

## Possible Extensions

- Add fine calculation for overdue books
- Add a GUI (Tkinter) or web interface (Flask/Django)
- Add book categories/genres and filter by them
- Add reservation queueing for books that are fully checked out
- Switch JSON storage to SQLite for larger libraries

## License

Free to use and modify for learning or coursework purposes.
