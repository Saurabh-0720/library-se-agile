# Traceability Matrix - Library Book Management System

## Sprint 1: Book Registration (Tag: v0.1)

| User Story ID | User Story | Code Implementation | Test Case(s) | Git Tag |
|---------------|------------|---------------------|--------------|---------|
| US-001 | Add Books to Library | `library.py::Library.add_book()` | `test_library.py::TestSprint1::test_add_book_success` | v0.1 |
| US-002 | Prevent Duplicate Book IDs | `library.py::Library.add_book()` | `test_library.py::TestSprint1::test_add_duplicate_book_raises_error` | v0.1 |

**Sprint 1 Summary:**
- Features Delivered: Book registration with duplicate prevention
- Tests Written: 3 test cases
- Branch: feature/sprint-1
- Release Tag: v0.1

# on testing the feature on terminal 
``` 
saurabhsati@Saurabhs-MacBook-Air library-se % python3 -m unittest discover -s tests -p "test_*.py" -v
test_add_book_success (test_library.TestSprint1.test_add_book_success) ... ok
test_add_duplicate_book_raises_error (test_library.TestSprint1.test_add_duplicate_book_raises_error)
Test that adding duplicate book ID raises ValueError ... ok
test_add_multiple_books (test_library.TestSprint1.test_add_multiple_books)
Test adding multiple different books ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.001s

OK
```

## Sprint 2: Borrow and Return Books (Tag: v0.2)

| User Story ID | User Story | Code Implementation | Test Case(s) | Git Tag |
|---------------|------------|---------------------|--------------|---------|
| US-003 | Borrow Available Books | `library.py::Library.borrow_book()` | `test_library.py::TestSprint2::test_borrow_available_book` | v0.2 |
| US-004 | Prevent Borrowing Unavailable Books | `library.py::Library.borrow_book()` | `test_library.py::TestSprint2::test_borrow_unavailable_book_raises_error` | v0.2 |
| US-005 | Return Borrowed Books | `library.py::Library.return_book()` | `test_library.py::TestSprint2::test_return_book_updates_status` | v0.2 |

**Sprint 2 Summary:**
- Features Delivered: Book borrowing and return functionality
- Tests Written: 6 test cases
- Branch: feature/sprint-2
- Release Tag: v0.2

# on testing the feature on terminal 
```
saurabhsati@Saurabhs-MacBook-Air library-se % python3 -m unittest discover -s tests -p "test_*.py" -v
test_add_book_success (test_library.TestSprint1.test_add_book_success) ... ok
test_add_duplicate_book_raises_error (test_library.TestSprint1.test_add_duplicate_book_raises_error)
Test that adding duplicate book ID raises ValueError ... ok
test_add_multiple_books (test_library.TestSprint1.test_add_multiple_books)
Test adding multiple different books ... ok
test_borrow_available_book (test_library.TestSprint2.test_borrow_available_book)
Test borrowing an available book ... ok
test_borrow_nonexistent_book_raises_error (test_library.TestSprint2.test_borrow_nonexistent_book_raises_error)
Test borrowing a book that doesn't exist ... ok
test_borrow_unavailable_book_raises_error (test_library.TestSprint2.test_borrow_unavailable_book_raises_error)
Test that borrowing an already borrowed book raises ValueError ... ok
test_multiple_borrow_return_cycle (test_library.TestSprint2.test_multiple_borrow_return_cycle)
Test multiple borrow and return cycles ... ok
test_return_book_updates_status (test_library.TestSprint2.test_return_book_updates_status)
Test that returning a book updates status correctly ... ok
test_return_nonexistent_book_raises_error (test_library.TestSprint2.test_return_nonexistent_book_raises_error)
Test returning a book that doesn't exist ... ok

----------------------------------------------------------------------
Ran 9 tests in 0.000s

OK
saurabhsati@Saurabhs-MacBook-Air library-se % 
```

