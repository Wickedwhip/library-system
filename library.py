import json
import os

class Library:
    def __init__(self, books_file="book_list.txt", data_file="library_data.json"):
        self.books_file = books_file
        self.data_file = data_file
        self.books = self.load_books()
        self.issued_books = self.load_data()

    def load_books(self):
        if not os.path.exists(self.books_file):
            return []
        with open(self.books_file, "r") as file:
            return [line.strip() for line in file if line.strip()]

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as file:
                return json.load(file)
        return {}

    def save_data(self):
        with open(self.data_file, "w") as file:
            json.dump(self.issued_books, file, indent=4)

    def list_books(self):
        print("\n📚 Available Books:")
        for book in self.books:
            if book not in self.issued_books:
                print(f" - {book}")
        print()

    def add_book(self, title):
        self.books.append(title)
        with open(self.books_file, "a") as file:
            file.write(f"\n{title}")
        print(f"✅ '{title}' has been added to the library.")

    def issue_book(self, title, borrower):
        if title not in self.books:
            print("❌ That book does not exist in the library.")
            return
        if title in self.issued_books:
            print("⚠️ That book is already issued.")
            return
        self.issued_books[title] = borrower
        self.save_data()
        print(f"📖 '{title}' issued to {borrower}.")

    def return_book(self, title):
        if title in self.issued_books:
            del self.issued_books[title]
            self.save_data()
            print(f"🔙 '{title}' has been returned.")
        else:
            print("❌ That book is not currently issued.")
