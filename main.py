from library import Library

def main():
    lib = Library()

    while True:
        print("""
======== Library Management System ========
1. List available books
2. Add a new book
3. Issue a book
4. Return a book
5. Exit
===========================================
""")
        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            lib.list_books()
        elif choice == "2":
            title = input("Enter book title: ").strip()
            lib.add_book(title)
        elif choice == "3":
            title = input("Enter book title to issue: ").strip()
            borrower = input("Enter borrower name: ").strip()
            lib.issue_book(title, borrower)
        elif choice == "4":
            title = input("Enter book title to return: ").strip()
            lib.return_book(title)
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid choice, try again.")

if __name__ == "__main__":
    main()
