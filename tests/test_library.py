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
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])
        self.library.return_book("B001")
        self.assertFalse(self.library.books["B001"]["borrowed"])
        
        self.library.borrow_book("B001")
        self.assertTrue(self.library.books["B001"]["borrowed"])
        
if __name__ == '__main__':
    unittest.main()