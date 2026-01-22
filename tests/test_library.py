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


if __name__ == '__main__':
    unittest.main()