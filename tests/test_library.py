import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.library import Library


class TestSprint1(unittest.TestCase):
    
    def setUp(self):
        self.library = Library()
    
    def test_add_book_success(self):
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.assertIn("B001", self.library.books)
        self.assertEqual(self.library.books["B001"]["title"], "Python Programming")
        self.assertEqual(self.library.books["B001"]["author"], "John Doe")
        self.assertFalse(self.library.books["B001"]["borrowed"])
    
    def test_add_duplicate_book_raises_error(self):
        self.library.add_book("B001", "Python Programming", "John Doe")
        with self.assertRaises(ValueError) as context:
            self.library.add_book("B001", "Another Book", "Jane Smith")
        self.assertIn("already exists", str(context.exception))
    
    def test_add_multiple_books(self):
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.library.add_book("B002", "Java Basics", "Jane Smith")
        self.library.add_book("B003", "C++ Guide", "Bob Johnson")
        self.assertEqual(len(self.library.books), 3)

class TestSprint2(unittest.TestCase):
    
    def setUp(self):
        self.library = Library()
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.library.add_book("B002", "Java Basics", "Jane Smith")
    
    def test_borrow_available_book(self):
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])
    
    def test_borrow_unavailable_book_raises_error(self):
        self.library.borrow_book("B001")
        with self.assertRaises(ValueError) as context:
            self.library.borrow_book("B001")
        self.assertIn("already borrowed", str(context.exception))
    
    def test_return_book_updates_status(self):
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])
        
        self.library.return_book("B001")
        self.assertFalse(self.library.books["B001"]["borrowed"])
    
    def test_borrow_nonexistent_book_raises_error(self):
        with self.assertRaises(ValueError) as context:
            self.library.borrow_book("B999")
        self.assertIn("not found", str(context.exception))
    
    def test_return_nonexistent_book_raises_error(self):
        with self.assertRaises(ValueError) as context:
            self.library.return_book("B999")
        self.assertIn("not found", str(context.exception))
    
    def test_multiple_borrow_return_cycle(self):
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])
        self.library.return_book("B001")
        self.assertFalse(self.library.books["B001"]["borrowed"])
        
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])

class TestSprint3(unittest.TestCase):
    
    def setUp(self):
        self.library = Library()
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.library.add_book("B002", "Java Basics", "Jane Smith")
        self.library.borrow_book("B001")
    
    def test_report_contains_header(self):
        report = self.library.generate_report()
        self.assertIn("LIBRARY BOOK MANAGEMENT SYSTEM", report)
        self.assertIn("Book ID", report)
        self.assertIn("Title", report)
        self.assertIn("Author", report)
        self.assertIn("Status", report)
    
    def test_report_contains_book_entries(self):
        report = self.library.generate_report()
        self.assertIn("B001", report)
        self.assertIn("Python Programming", report)
        self.assertIn("John Doe", report)
    
    def test_report_shows_borrowed_status(self):
        report = self.library.generate_report()
        self.assertIn("Borrowed", report)
        self.assertIn("Available", report)
    
    def test_report_with_empty_library(self):
        empty_library = Library()
        report = empty_library.generate_report()
        self.assertIn("No books in the library", report)
    
    def test_report_with_multiple_books(self):
        self.library.add_book("B003", "C++ Guide", "Bob Johnson")
        report = self.library.generate_report()
        
        self.assertIn("B001", report)
        self.assertIn("B002", report)
        self.assertIn("B003", report)


class TestAdditionalFeatures(unittest.TestCase):
    
    def setUp(self):
        self.library = Library()
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.library.add_book("B002", "Java Basics", "Jane Smith")
        self.library.add_book("B003", "C++ Guide", "Bob Johnson")
        self.library.borrow_book("B001")
    
    def test_get_book_count(self):
        self.assertEqual(self.library.get_book_count(), 3)
    
    def test_get_available_count(self):
        self.assertEqual(self.library.get_available_count(), 2)
    
    def test_get_borrowed_count(self):
        self.assertEqual(self.library.get_borrowed_count(), 1)

if __name__ == '__main__':
    unittest.main()