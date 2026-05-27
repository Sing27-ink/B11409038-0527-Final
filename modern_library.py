import os
import json

class LibrarySystem:
    LIBRARY_FILE = "books.json"

    def __init__(self):
        self.library_data = []
        self.load_library_data()

    def load_library_data(self):
        """Load library data from a JSON file."""
        if os.path.exists(self.LIBRARY_FILE):
            try:
                with open(self.LIBRARY_FILE, "r", encoding="utf-8") as file:
                    self.library_data = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Error: Failed to load library data. Starting with an empty library.")
                self.library_data = []
        else:
            self.library_data = []

    def save_library_data(self):
        """Save library data to a JSON file."""
        try:
            with open(self.LIBRARY_FILE, "w", encoding="utf-8") as file:
                json.dump(self.library_data, file, ensure_ascii=False, indent=4)
        except IOError:
            print("Error: Failed to save library data.")

    def is_isbn_exist(self, isbn):
        """Check if an ISBN already exists in the library data."""
        return any(book['isbn'] == isbn for book in self.library_data)

    def add_book(self, title, isbn, status):
        """Add a new book to the library."""
        if not self.is_isbn_exist(isbn):
            self.library_data.append({"title": title, "isbn": isbn, "status": status})
            print("Success")
        else:
            print("ISBN already exists")

    def show_books(self):
        """Display all books in the library."""
        for book in self.library_data:
            print(f"書名: {book['title']}, ISBN: {book['isbn']}, 狀態: {book['status']}")

    def borrow_book(self, isbn):
        """Update the status of a book to 'borrowed'."""
        for book in self.library_data:
            if book['isbn'] == isbn:
                if book['status'] == "available":
                    book['status'] = "borrowed"
                    print("Updated")
                else:
                    print("Book is already borrowed")
                return
        print("Book not found")

    def handle_command(self, command):
        """Handle user commands."""
        if command == "exit":
            self.save_library_data()
            print("系統關閉")
            return False

        elif command.startswith("add "):
            parts = command[4:].split("/")
            if len(parts) == 3:
                self.add_book(parts[0], parts[1], parts[2])
            else:
                print("Format Error")

        elif command == "show":
            self.show_books()

        elif command.startswith("borrow "):
            isbn = command[7:]
            self.borrow_book(isbn)

        else:
            print("Unknown Command")
        return True


def main():
    library = LibrarySystem()
    print("=== 圖書管理系統 v1.0 (Modern) ===")

    while True:
        command = input("> ").strip()
        if not library.handle_command(command):
            break


if __name__ == "__main__":
    main()