"""
main.py
Command-line interface for the Library Management System.
Run with: python main.py
"""

from library import Library


def print_menu():
    print("""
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
=====================================================================""")


def print_books(books):
    if not books:
        print("No books found.")
        return
    for b in books:
        print(" ", b)


def print_members(members):
    if not members:
        print("No members found.")
        return
    for m in members:
        print(" ", m)


def main():
    library = Library()

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            title = input("Book title: ").strip()
            author = input("Author: ").strip()
            copies_input = input("Number of copies [1]: ").strip()
            copies = int(copies_input) if copies_input else 1
            book = library.add_book(title, author, copies)
            print(f"Added: {book}")

        elif choice == "2":
            name = input("Member name: ").strip()
            email = input("Email (optional): ").strip()
            member = library.add_member(name, email)
            print(f"Added: {member}")

        elif choice == "3":
            book_id = input("Book ID: ").strip()
            member_id = input("Member ID: ").strip()
            success, message = library.issue_book(book_id, member_id)
            print(message)

        elif choice == "4":
            book_id = input("Book ID: ").strip()
            member_id = input("Member ID: ").strip()
            success, message = library.return_book(book_id, member_id)
            print(message)

        elif choice == "5":
            keyword = input("Enter title keyword: ").strip()
            print_books(library.search_by_title(keyword))

        elif choice == "6":
            keyword = input("Enter author keyword: ").strip()
            print_books(library.search_by_author(keyword))

        elif choice == "7":
            print_books(library.list_books())

        elif choice == "8":
            print_members(library.list_members())

        elif choice == "9":
            overdue = library.overdue_records()
            if not overdue:
                print("No overdue books.")
            else:
                for r in overdue:
                    book = library.books.get(r["book_id"])
                    member = library.members.get(r["member_id"])
                    title = book.title if book else r["book_id"]
                    name = member.name if member else r["member_id"]
                    print(f"  '{title}' borrowed by {name} — due {r['due_date'][:10]}")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
