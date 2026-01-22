"""
Unit Tests for Library Book Management System
CS2042 - Software Engineering Assignment
"""

import unittest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.library import Library


class TestSprint1(unittest.TestCase):
    """Test cases for Sprint 1: Book Registration"""
    
    def setUp(self):
        """Set up test library before each test"""
        self.library = Library()
    
    def test_add_book_success(self):
        """Test successful addition of a book"""
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.assertIn("B001", self.library.books)
        self.assertEqual(self.library.books["B001"]["title"], "Python Programming")
        self.assertEqual(self.library.books["B001"]["author"], "John Doe")
        self.assertFalse(self.library.books["B001"]["borrowed"])
    
    def test_add_duplicate_book_raises_error(self):
        """Test that adding duplicate book ID raises ValueError"""
        self.library.add_book("B001", "Python Programming", "John Doe")
        with self.assertRaises(ValueError) as context:
            self.library.add_book("B001", "Another Book", "Jane Smith")
        self.assertIn("already exists", str(context.exception))
    
    def test_add_multiple_books(self):
        """Test adding multiple different books"""
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.library.add_book("B002", "Java Basics", "Jane Smith")
        self.library.add_book("B003", "C++ Guide", "Bob Johnson")
        self.assertEqual(len(self.library.books), 3)


class TestSprint2(unittest.TestCase):
    """Test cases for Sprint 2: Borrow and Return Book"""
    
    def setUp(self):
        """Set up test library with books"""
        self.library = Library()
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.library.add_book("B002", "Java Basics", "Jane Smith")
    
    def test_borrow_available_book(self):
        """Test borrowing an available book"""
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])
    
    def test_borrow_unavailable_book_raises_error(self):
        """Test that borrowing an already borrowed book raises ValueError"""
        self.library.borrow_book("B001")
        with self.assertRaises(ValueError) as context:
            self.library.borrow_book("B001")
        self.assertIn("already borrowed", str(context.exception))
    
    def test_return_book_updates_status(self):
        """Test that returning a book updates status correctly"""
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])
        
        self.library.return_book("B001")
        self.assertFalse(self.library.books["B001"]["borrowed"])
    
    def test_borrow_nonexistent_book_raises_error(self):
        """Test borrowing a book that doesn't exist"""
        with self.assertRaises(ValueError) as context:
            self.library.borrow_book("B999")
        self.assertIn("not found", str(context.exception))
    
    def test_return_nonexistent_book_raises_error(self):
        """Test returning a book that doesn't exist"""
        with self.assertRaises(ValueError) as context:
            self.library.return_book("B999")
        self.assertIn("not found", str(context.exception))
    
    def test_multiple_borrow_return_cycle(self):
        """Test multiple borrow and return cycles"""
        # First cycle
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])
        self.library.return_book("B001")
        self.assertFalse(self.library.books["B001"]["borrowed"])
        
        # Second cycle
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])


class TestSprint3(unittest.TestCase):
    """Test cases for Sprint 3: Library Report"""
    
    def setUp(self):
        """Set up test library with books"""
        self.library = Library()
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.library.add_book("B002", "Java Basics", "Jane Smith")
        self.library.borrow_book("B001")
    
    def test_report_contains_header(self):
        """Test that report contains proper header"""
        report = self.library.generate_report()
        self.assertIn("LIBRARY BOOK MANAGEMENT SYSTEM", report)
        self.assertIn("Book ID", report)
        self.assertIn("Title", report)
        self.assertIn("Author", report)
        self.assertIn("Status", report)
    
    def test_report_contains_book_entries(self):
        """Test that report contains at least one book entry"""
        report = self.library.generate_report()
        self.assertIn("B001", report)
        self.assertIn("Python Programming", report)
        self.assertIn("John Doe", report)
    
    def test_report_shows_borrowed_status(self):
        """Test that report correctly shows borrowed status"""
        report = self.library.generate_report()
        self.assertIn("Borrowed", report)
        self.assertIn("Available", report)
    
    def test_report_with_empty_library(self):
        """Test report generation with no books"""
        empty_library = Library()
        report = empty_library.generate_report()
        self.assertIn("No books in the library", report)
    
    def test_report_with_multiple_books(self):
        """Test report with multiple books in different states"""
        self.library.add_book("B003", "C++ Guide", "Bob Johnson")
        report = self.library.generate_report()
        
        # Check all books are in report
        self.assertIn("B001", report)
        self.assertIn("B002", report)
        self.assertIn("B003", report)


class TestAdditionalFeatures(unittest.TestCase):
    """Additional test cases for helper methods"""
    
    def setUp(self):
        """Set up test library"""
        self.library = Library()
        self.library.add_book("B001", "Python Programming", "John Doe")
        self.library.add_book("B002", "Java Basics", "Jane Smith")
        self.library.add_book("B003", "C++ Guide", "Bob Johnson")
        self.library.borrow_book("B001")
    
    def test_get_book_count(self):
        """Test total book count"""
        self.assertEqual(self.library.get_book_count(), 3)
    
    def test_get_available_count(self):
        """Test available book count"""
        self.assertEqual(self.library.get_available_count(), 2)
    
    def test_get_borrowed_count(self):
        """Test borrowed book count"""
        self.assertEqual(self.library.get_borrowed_count(), 1)


if __name__ == '__main__':
    unittest.main()