import os
import json

LIBRARY_FILE = "books.json"

def load_library_data():
    """Load library data from a JSON file."""
    if os.path.exists(LIBRARY_FILE):
        with open(LIBRARY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []

def save_library_data(library_data):
    """Save library data to a JSON file."""
    with open(LIBRARY_FILE, "w", encoding="utf-8") as file:
        json.dump(library_data, file, ensure_ascii=False, indent=4)

def is_isbn_exist(library_data, isbn):
    """Check if an ISBN already exists in the library data."""
    return any(book['isbn'] == isbn for book in library_data)

def add_book(library_data, title, isbn, status):
    """Add a new book to the library."""
    if not is_isbn_exist(library_data, isbn):
        library_data.append({"title": title, "isbn": isbn, "status": status})
        print("Success")
    else:
        print("ISBN already exists")

def show_books(library_data):
    """Display all books in the library."""
    for book in library_data:
        print(f"書名: {book['title']}, ISBN: {book['isbn']}, 狀態: {book['status']}")

def borrow_book(library_data, isbn):
    """Update the status of a book to 'borrowed'."""
    for book in library_data:
        if book['isbn'] == isbn:
            if book['status'] == "available":
                book['status'] = "borrowed"
                print("Updated")
            else:
                print("Book is already borrowed")
            return
    print("Book not found")

def return_book(library_data, isbn):
    """Update the status of a book to 'available'."""
    for book in library_data:
        if book['isbn'] == isbn:
            if book['status'] == "borrowed":
                book['status'] = "available"
                print("Book returned")
            else:
                print("Book is not borrowed")
            return
    print("Book not found")

def main():
    library_data = load_library_data()
    print("=== 圖書管理系統 v1.0 (Modern) ===")
    
    while True:
        command = input("> ").strip()
        
        if command == "exit":
            save_library_data(library_data)
            print("系統關閉")
            break
            
        elif command.startswith("add "):
            parts = command[4:].split("/")
            if len(parts) == 3:
                add_book(library_data, parts[0], parts[1], parts[2])
            else:
                print("Format Error")
                
        elif command == "show":
            show_books(library_data)
                
        elif command.startswith("borrow "):
            isbn = command[7:]
            borrow_book(library_data, isbn)
        
        elif command.startswith("return "):
            isbn = command[7:]
            return_book(library_data, isbn)
        
        else:
            print("Unknown Command")

if __name__ == "__main__":
    main()