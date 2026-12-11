# MODULE 04 - LIBRARY MANAGEMENT SYSTEM
# OOP + File Handling + Exception Handling

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author

    def to_line(self):
        return f"{self.book_id},{self.title},{self.author}\n"

class Library:
    def __init__(self):
        self.file_name = "library.txt"

    def add_book(self):
        try:
            book_id = input("Enter Book ID: ")
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            book = Book(book_id, title, author)
            with open(self.file_name, "a") as f:
                f.write(book.to_line())
            print("Book Added Successfully!")
        except Exception as e:
            print("Error:", e)

    def view_books(self):
        try:
            with open(self.file_name, "r") as f:
                books = f.readlines()
                if not books:
                    print("No Books Found!")
                else:
                    print("\n--- Library Books ---")
                    for line in books:
                        bid, title, author = line.strip().split(",")
                        print(f"ID: {bid} | Title: {title} | Author: {author}")
        except FileNotFoundError:
            print("No books yet! Add books first.")
        except Exception as e:
            print("Error:", e)

    def search_book(self):
        try:
            search = input("Enter Book Title to Search: ").lower()
            found = False
            with open(self.file_name, "r") as f:
                for line in f:
                    bid, title, author = line.strip().split(",")
                    if search in title.lower():
                        print(f"Found! ID: {bid} | Title: {title} | Author: {author}")
                        found = True
            if not found:
                print("Book Not Found!")
        except FileNotFoundError:
            print("No file found!")
        except Exception as e:
            print("Error:", e)

    def delete_book(self):
        try:
            delete_id = input("Enter Book ID to Delete: ")
            with open(self.file_name, "r") as f:
                books = f.readlines()
            new_books = [b for b in books if b.split(",")[0] != delete_id]
            if len(new_books) == len(books):
                print("Book ID Not Found!")
            else:
                with open(self.file_name, "w") as f:
                    f.writelines(new_books)
                print("Book Deleted Successfully!")
        except FileNotFoundError:
            print("No file found!")
        except Exception as e:
            print("Error:", e)

# MAIN MENU
lib = Library()
while True:
    print("\n=== CODOMAX LIBRARY ===")
    print("1. Add Book | 2. View Books | 3. Search Book | 4. Delete Book | 5. Exit")
    try:
        ch = int(input("Enter Choice: "))
        if ch == 1:
            lib.add_book()
        elif ch == 2:
            lib.view_books()
        elif ch == 3:
            lib.search_book()
        elif ch == 4:
            lib.delete_book()
        elif ch == 5:
            print("Thank You! Visit Again!")
            break
        else:
            print("Invalid Choice!")
    except ValueError:
        print("Please enter number 1-5!")
