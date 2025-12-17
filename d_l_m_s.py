class Book():
    def __init__(self, title, author, book_id, total_copies):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.total_copies = total_copies
        self.available_copies = total_copies
    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}, Available Copies: {self.available_copies}"
class Library():
    def __init__(self):
        self.books = {}
        self.users = {}
        self.borrow_records  = []
    #add new book
    def add_new_book(self, title, author, book_id, total_copies):
        if not title.strip() or not author.strip():
            return "Title or Author cannot be empty"
        if book_id in self.books:
            return "This book is already exist"
        self.books[book_id] = Book(title, author, book_id, total_copies)
        return "New book added successfully"
    #search book by title
    def search_book_by_title(self, title):
        for t in self.books.values():
            if t.title == title:
                return t
        return "Book not found"
    #search book by author
    def search_book_by_author(self,author):
        author = author.strip().lower()
        results = []
        for a in self.books.values():
            if a.author.lower().strip() == author:
                results.append(a)
        return results if results else "Book not found"
    def borrow_book(self, user_id, user_name, book_id):
        if book_id not in self.books:
            return "Book ID not found" 
        if user_id not in self.users:
            self.users[user_id] = User(user_id, user_name)
        book = self.books[book_id]
        if book.available_copies <= 0:
            return "No copies available"
        book.available_copies -= 1
        self.users[user_id].borrowed_books.append(book_id)
        self.borrow_records.append((user_id, book_id))
        return "Book borrowed successfully"
    def return_book(self, user_id, book_id):
            if user_id not in self.users:
                return "User ID not found"
            if book_id not in self.books:
                return "Book ID not found"
            if book_id not in self.users[user_id].borrowed_books:
                return "This book was not borrowed by the user."
            book = self.books[book_id]
            book.available_copies += 1
            self.users[user_id].borrowed_books.remove(book_id)
            return "book successfully returned"
    def view_all_books(self):
        books_list = []
        for book in self.books.values():
            books_list.append(book)
        return books_list
    def check_book_availability(self, book_id):
        if book_id in self.books:
            return self.books[book_id].available_copies
        else:
            return "Book not found"
class User():
    def __init__(self, user_id, user_name):
        self.user_id = user_id
        self.user_name = user_name
        self.borrowed_books = []