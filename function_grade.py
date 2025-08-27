
# Simple Library Management System

library = ["python for begingers", "data structure", "computer science", "social study"]
borrowed_books = 0
student_id = 1

def start():
    global student_id
    while True:

        print("""
1. Display all books
2. Add books
3. borrow book
4. Return book
5. Borrowed books
6. Students that borrowed books
7. Exit
        """)
        print("Please enter a number between 1 and 7.")

        user_choice = input(">>>> ")
        user_choice = int(user_choice)
        call_function(user_choice)
        
def call_function(user_choice):
    if user_choice == 1:
        display_books()
    elif user_choice == 2:
        book_name = input("book to add \n>>>")
        add_book(book_name)
    elif user_choice == 3:
        book_name = input("book to borrow\n")
        borrow_book(book_name)
    elif user_choice == 4:
        book_name = input("book to return\n")
        return_book(book_name)
    elif user_choice == 5:
        display_borrowed()
    elif user_choice == 6:
        show_borrowers()
    elif user_choice == 7:
        print("Exiting...")
        exit()
    else:
        print("Invalid option")
    

def display_books():
    if len(library) != 0:
        for book in library:
            print(book)
    else:
        print("no books in the library")

def add_book(book_name):
    if not book_name:
        print("Please provide a book name.")
        return
    if book_name in library:
        print("book already exited")
    else:
        library.append(book_name)
        print(f"{book_name} successfully added")

# Keep a track of who borrowed what
borrowed = {}  # book_name -> student_id

def borrow_book(book_name):
    global borrowed, student_id
    if book_name not in library:
        print("book not found in library")
        return
    if book_name in borrowed:
        print("book already borrowed")
        return
    borrowed[book_name] = student_id
    print(f"{book_name} borrowed by student {student_id}")
    student_id += 1

def return_book(book_name):
    if book_name in borrowed:
        del borrowed[book_name]
        print(f"{book_name} returned")
    else:
        print("book was not borrowed")

def display_borrowed():
    if borrowed:
        print("Borrowed Books:")
        for b, sid in borrowed.items():
            print(f"- {b} by student {sid}")
    else:
        print("no books are currently borrowed")

def show_borrowers():
    if borrowed:
        borrowers = sorted(set(borrowed.values()))
        print("Students that borrowed books:")
        for sid in borrowers:
            print(f"- Student {sid}")
    else:
        print("no borrowers yet")

if __name__ == "__main__":
    start()
