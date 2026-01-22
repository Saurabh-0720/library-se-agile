This is a **Library Book Management System** built using Python. It allows librarians to:
- Add books to the library inventory
- Track which books are borrowed or available
- Return borrowed books
- Generate comprehensive library reports

The system stores all data in-memory (no database) using Python dictionaries, making it lightweight and easy to use.

---

## ✨ Features

### Sprint 1: Book Registration (v0.1)
- ✅ Add new books with Book ID, Title, and Author
- ✅ Prevent duplicate Book IDs
- ✅ Store books in memory

### Sprint 2: Borrow and Return (v0.2)
- ✅ Borrow available books
- ✅ Return borrowed books
- ✅ Prevent borrowing already borrowed books
- ✅ Error handling for invalid operations

### Sprint 3: Library Reports (v0.3)
- ✅ Generate formatted library status reports
- ✅ View all books with their current status
- ✅ Track library statistics (total, available, borrowed)

---

## 🚀 Installation

### Prerequisites
- **Python 3.7 or higher** installed on your system
- **Git** (optional, for cloning)

### Step 1: Clone or Download

**Option A: Clone with Git**
```bash
git clone https://github.com/Saurabh-0720/library-se-agile.git
cd library-se-agile
```

**Option B: Download ZIP**
1. Go to: https://github.com/Saurabh-0720/library-se-agile
2. Click "Code" → "Download ZIP"
3. Extract the ZIP file
4. Open Terminal/Command Prompt and navigate to the folder:
```bash
cd path/to/library-se-agile
```

### Step 2: Verify Installation
```bash
# Check Python version
python3 --version

# Verify project structure
ls -la
```

You should see:
```
src/          # Source code
tests/        # Test files
docs/         # Documentation
README.md     # This file
```

---

## 💻 How to Use the System

### Method 1: Interactive Python Shell (Recommended for Beginners)

**Step 1: Open Python Interactive Shell**
```bash
python3
```

**Step 2: Import the Library Class**
```python
from src.library import Library

# Create a library instance
my_library = Library()
```

**Step 3: Add Books**
```python
# Add your first book
my_library.add_book("B001", "Python Programming", "John Doe")
print("Book added successfully!")

# Add more books
my_library.add_book("B002", "Java Basics", "Jane Smith")
my_library.add_book("B003", "Data Structures", "Bob Johnson")

# See how many books you have
print(f"Total books: {my_library.get_book_count()}")
```

**Step 4: Borrow a Book**
```python
# Borrow a book
my_library.borrow_book("B001")
print("Book B001 borrowed successfully!")

# Check statistics
print(f"Available books: {my_library.get_available_count()}")
print(f"Borrowed books: {my_library.get_borrowed_count()}")
```

**Step 5: Return a Book**
```python
# Return the borrowed book
my_library.return_book("B001")
print("Book B001 returned successfully!")
```

**Step 6: Generate Report**
```python
# View the library status
report = my_library.generate_report()
print(report)
```

**Step 7: Exit Python Shell**
```python
exit()
```

---

### Method 2: Create Your Own Script

**Step 1: Create a new file called `demo.py`**
```bash
touch demo.py
open demo.py  # or use any text editor
```

**Step 2: Add this code to `demo.py`:**
```python
#!/usr/bin/env python3
"""
Demo script for Library Management System
"""

from src.library import Library

def main():
    # Create library
    print("=" * 50)
    print("LIBRARY MANAGEMENT SYSTEM - DEMO")
    print("=" * 50)
    
    library = Library()
    
    # Add books
    print("\n1. Adding books to library...")
    library.add_book("B001", "Python Programming", "John Doe")
    library.add_book("B002", "Java Basics", "Jane Smith")
    library.add_book("B003", "C++ Guide", "Bob Johnson")
    library.add_book("B004", "Data Structures", "Alice Williams")
    print(f"   ✓ Added {library.get_book_count()} books")
    
    # Borrow some books
    print("\n2. Borrowing books...")
    library.borrow_book("B001")
    library.borrow_book("B003")
    print(f"   ✓ Borrowed 2 books")
    
    # Show statistics
    print("\n3. Library Statistics:")
    print(f"   • Total books: {library.get_book_count()}")
    print(f"   • Available: {library.get_available_count()}")
    print(f"   • Borrowed: {library.get_borrowed_count()}")
    
    # Generate report
    print("\n4. Library Status Report:")
    print(library.generate_report())
    
    # Return a book
    print("5. Returning book B001...")
    library.return_book("B001")
    print("   ✓ Book returned")
    
    # Final report
    print("\n6. Updated Library Status:")
    print(library.generate_report())

if __name__ == "__main__":
    main()
```

**Step 3: Run the script**
```bash
python3 demo.py
```

**Expected Output:**
```
==================================================
LIBRARY MANAGEMENT SYSTEM - DEMO
==================================================

1. Adding books to library...
   ✓ Added 4 books

2. Borrowing books...
   ✓ Borrowed 2 books

3. Library Statistics:
   • Total books: 4
   • Available: 2
   • Borrowed: 2

4. Library Status Report:
======================================================================
LIBRARY BOOK MANAGEMENT SYSTEM - STATUS REPORT
======================================================================
Book ID      Title                     Author               Status      
----------------------------------------------------------------------
B001         Python Programming        John Doe             Borrowed    
B002         Java Basics               Jane Smith           Available   
B003         C++ Guide                 Bob Johnson          Borrowed    
B004         Data Structures           Alice Williams       Available   
======================================================================

5. Returning book B001...
   ✓ Book returned

6. Updated Library Status:
[Updated report showing B001 as Available]
```

---

## 🧪 Running Tests

### Run All Tests
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

**Expected Output:**
```
test_add_book_success (tests.test_library.TestSprint1) ... ok
test_add_duplicate_book_raises_error (tests.test_library.TestSprint1) ... ok
test_add_multiple_books (tests.test_library.TestSprint1) ... ok
test_borrow_available_book (tests.test_library.TestSprint2) ... ok
test_borrow_unavailable_book_raises_error (tests.test_library.TestSprint2) ... ok
test_return_book_updates_status (tests.test_library.TestSprint2) ... ok
test_borrow_nonexistent_book_raises_error (tests.test_library.TestSprint2) ... ok
test_return_nonexistent_book_raises_error (tests.test_library.TestSprint2) ... ok
test_multiple_borrow_return_cycle (tests.test_library.TestSprint2) ... ok
test_report_contains_header (tests.test_library.TestSprint3) ... ok
test_report_contains_book_entries (tests.test_library.TestSprint3) ... ok
test_report_shows_borrowed_status (tests.test_library.TestSprint3) ... ok
test_report_with_empty_library (tests.test_library.TestSprint3) ... ok
test_report_with_multiple_books (tests.test_library.TestSprint3) ... ok
test_get_book_count (tests.test_library.TestAdditionalFeatures) ... ok
test_get_available_count (tests.test_library.TestAdditionalFeatures) ... ok
test_get_borrowed_count (tests.test_library.TestAdditionalFeatures) ... ok

----------------------------------------------------------------------
Ran 17 tests in 0.003s

OK
```

### Run Specific Sprint Tests
```bash
# Sprint 1 tests only
python3 -m unittest tests.test_library.TestSprint1 -v

# Sprint 2 tests only
python3 -m unittest tests.test_library.TestSprint2 -v

# Sprint 3 tests only
python3 -m unittest tests.test_library.TestSprint3 -v
```

---

## 📁 Project Structure

```
library-se-agile/
│
├── src/                          # Source code directory
│   ├── __init__.py              # Makes src a Python package
│   └── library.py               # Main Library class implementation
│
├── tests/                        # Test directory
│   ├── __init__.py              # Makes tests a Python package
│   └── test_library.py          # All unit tests (17 tests)
│
├── docs/                         # Documentation directory
│   ├── USER_STORIES.md          # User stories for all sprints
│   └── TRACEABILITY.md          # Traceability matrix
│
├── README.md                     # This file - project documentation
└── .gitignore                    # Git ignore file
```

---

## 🔄 Sprint Development

This project was developed using **Agile methodology** with 3 sprints:

### Sprint 1: Book Registration (v0.1)
```bash
git checkout v0.1  # View Sprint 1 code
```
- Features: Add books, prevent duplicates
- Tests: 3 test cases

### Sprint 2: Borrow and Return (v0.2)
```bash
git checkout v0.2  # View Sprint 2 code
```
- Features: Borrow books, return books, status tracking
- Tests: 6 test cases

### Sprint 3: Library Reports (v0.3)
```bash
git checkout v0.3  # View Sprint 3 code (current)
```
- Features: Generate reports, track statistics
- Tests: 8 test cases

---

## 📚 API Documentation

### Class: `Library`

#### `__init__(self)`
Initialize an empty library.

```python
library = Library()
```

---

#### `add_book(book_id, title, author)`
Add a new book to the library.

**Parameters:**
- `book_id` (str): Unique identifier for the book (e.g., "B001")
- `title` (str): Title of the book
- `author` (str): Author's name

**Returns:** None

**Raises:**
- `ValueError`: If book_id already exists

**Example:**
```python
library.add_book("B001", "Python Programming", "John Doe")
```

---

#### `borrow_book(book_id)`
Borrow a book from the library.

**Parameters:**
- `book_id` (str): ID of the book to borrow

**Returns:** None

**Raises:**
- `ValueError`: If book doesn't exist or is already borrowed

**Example:**
```python
library.borrow_book("B001")
```

---

#### `return_book(book_id)`
Return a borrowed book to the library.

**Parameters:**
- `book_id` (str): ID of the book to return

**Returns:** None

**Raises:**
- `ValueError`: If book doesn't exist

**Example:**
```python
library.return_book("B001")
```

---

#### `generate_report()`
Generate a formatted status report of all books.

**Parameters:** None

**Returns:** `str` - Formatted report with all book details

**Example:**
```python
report = library.generate_report()
print(report)
```

---

#### `get_book_count()`
Get total number of books in the library.

**Parameters:** None

**Returns:** `int` - Total book count

**Example:**
```python
total = library.get_book_count()
print(f"Total books: {total}")
```

---

#### `get_available_count()`
Get number of available (not borrowed) books.

**Parameters:** None

**Returns:** `int` - Available book count

**Example:**
```python
available = library.get_available_count()
print(f"Available books: {available}")
```

---

#### `get_borrowed_count()`
Get number of borrowed books.

**Parameters:** None

**Returns:** `int` - Borrowed book count

**Example:**
```python
borrowed = library.get_borrowed_count()
print(f"Borrowed books: {borrowed}")
```

---

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'src'"

**Solution:**
```bash
# Make sure you're in the project root directory
pwd  # Should show: .../library-se-agile

# Make sure __init__.py files exist
ls src/__init__.py
ls tests/__init__.py
```

---

### Issue: "ValueError: Book ID already exists"

**Cause:** Trying to add a book with a duplicate Book ID

**Solution:**
```python
# Use a different Book ID
library.add_book("B002", "New Book", "New Author")  # Instead of B001
```

---

### Issue: "ValueError: Book ID not found"

**Cause:** Trying to borrow/return a book that doesn't exist

**Solution:**
```python
# First add the book
library.add_book("B001", "Python Programming", "John Doe")

# Then borrow it
library.borrow_book("B001")
```

---

### Issue: "ValueError: Book already borrowed"

**Cause:** Trying to borrow a book that's already borrowed

**Solution:**
```python
# First return the book
library.return_book("B001")

# Then borrow it again
library.borrow_book("B001")
```

---

### Issue: Tests fail with import errors

**Solution:**
```bash
# Run tests from project root directory
cd ~/Desktop/library-se-agile
python3 -m unittest discover -s tests -p "test_*.py" -v
```

---

## 📊 Example Usage Scenarios

### Scenario 1: Library Opening Day
```python
from src.library import Library

# Start a new library
library = Library()

# Add initial book collection
library.add_book("B001", "To Kill a Mockingbird", "Harper Lee")
library.add_book("B002", "1984", "George Orwell")
library.add_book("B003", "Pride and Prejudice", "Jane Austen")

# Check inventory
print(f"Library opened with {library.get_book_count()} books")
```

### Scenario 2: Student Borrowing Books
```python
# Student borrows books for semester
library.borrow_book("B001")
library.borrow_book("B002")

print(f"Books borrowed: {library.get_borrowed_count()}")
print(f"Books available: {library.get_available_count()}")
```

### Scenario 3: End of Day Report
```python
# Librarian generates daily report
print(library.generate_report())
```

---

## 🤝 Contributing

This is an individual assignment project. No external contributions are accepted.

---

## 📝 License

This project is part of CS2042 coursework.

---

## 📧 Contact

For questions about this project, please contact through the course portal or GitHub issues.

---

## ⚠️ Important Notes

1. **In-Memory Storage:** All data is stored in memory. When you close Python, all data is lost. This is by design (assignment requirement).

2. **No Database:** This system does NOT use any database. It's intentionally simple for learning purposes.

3. **Thread Safety:** This system is NOT thread-safe. Don't use it in multi-threaded applications.

4. **Production Use:** This is an educational project. Don't use it for real library management without significant enhancements.

---

## 🎓 Learning Outcomes

By using and studying this system, you will learn:
- Object-oriented programming in Python
- Unit testing with unittest framework
- Git version control with branching and tagging
- Agile sprint-based development
- Requirements traceability
- Error handling and validation
- Documentation best practices

---

**Happy Learning! 📚**