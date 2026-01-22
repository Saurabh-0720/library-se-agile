class Library:
    
    def __init__(self):
        self.books = {}  
    
    def add_book(self, book_id, title, author):
        if book_id in self.books:
            raise ValueError(f"Book ID '{book_id}' already exists")
        
        self.books[book_id] = {
            'title': title,
            'author': author,
            'borrowed': False
        }

    def borrow_book(self, book_id):
        """
        Borrow a book from the library
        
        Args:
            book_id (str): ID of the book to borrow
            
        Raises:
            ValueError: If book doesn't exist or is already borrowed
        """
        if book_id not in self.books:
            raise ValueError(f"Book ID '{book_id}' not found")
        
        if self.books[book_id]['borrowed']:
            raise ValueError(f"Book ID '{book_id}' is already borrowed")
        
        self.books[book_id]['borrowed'] = True
    
    def return_book(self, book_id):
        """
        Return a borrowed book to the library
        
        Args:
            book_id (str): ID of the book to return
            
        Raises:
            ValueError: If book doesn't exist
        """
        if book_id not in self.books:
            raise ValueError(f"Book ID '{book_id}' not found")
        
        self.books[book_id]['borrowed'] = False
    
    # Sprint 3: Library Report
    def generate_report(self):
        """
        Generate a status report of all books in the library
        
        Returns:
            str: Formatted report with book details and status
        """
        report = "=" * 70 + "\n"
        report += "LIBRARY BOOK MANAGEMENT SYSTEM - STATUS REPORT\n"
        report += "=" * 70 + "\n"
        report += f"{'Book ID':<12} {'Title':<25} {'Author':<20} {'Status':<12}\n"
        report += "-" * 70 + "\n"
        
        if not self.books:
            report += "No books in the library.\n"
        else:
            for book_id, info in sorted(self.books.items()):
                status = "Borrowed" if info['borrowed'] else "Available"
                report += f"{book_id:<12} {info['title']:<25} {info['author']:<20} {status:<12}\n"
        
        report += "=" * 70 + "\n"
        return report
    
    def get_book_count(self):
        """Return total number of books in library"""
        return len(self.books)
    
    def get_available_count(self):
        """Return number of available books"""
        return sum(1 for book in self.books.values() if not book['borrowed'])
    
    def get_borrowed_count(self):
        """Return number of borrowed books"""
        return sum(1 for book in self.books.values() if book['borrowed'])