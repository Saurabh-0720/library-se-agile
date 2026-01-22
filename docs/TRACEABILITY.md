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

## Sprint 3: Library Reports (Tag: v0.3)

| User Story ID | User Story | Code Implementation | Test Case(s) | Git Tag |
|---------------|------------|---------------------|--------------|---------|
| US-006 | View Library Status Report | `library.py::Library.generate_report()` | `test_library.py::TestSprint3::test_report_contains_header` | v0.3 |
| US-007 | Track Library Statistics | `library.py::Library.get_book_count()` | `test_library.py::TestAdditionalFeatures::test_get_book_count` | v0.3 |

**Sprint 3 Summary:**
- Features Delivered: Library status report and statistics
- Tests Written: 8 test cases
- Branch: feature/sprint-3
- Release Tag: v0.3

## Overall Summary

| Sprint | User Stories | Code Functions | Test Cases | Git Tag | Status |
|--------|--------------|----------------|------------|---------|--------|
| Sprint-1 | 2 | 2 | 3 | v0.1 | ✅ Complete |
| Sprint-2 | 3 | 2 | 6 | v0.2 | ✅ Complete |
| Sprint-3 | 2 | 4 | 8 | v0.3 | ✅ Complete |
| **Total** | **7** | **8** | **17** | **3** | ✅ **Complete** |

# on testing the feature on terminal 
```
saurabhsati@Saurabhs-MacBook-Air library-se % python3 -m unittest discover -s tests -p "test_*.py" -v
test_get_available_count (test_library.TestAdditionalFeatures.test_get_available_count) ... ok
test_get_book_count (test_library.TestAdditionalFeatures.test_get_book_count) ... ok
test_get_borrowed_count (test_library.TestAdditionalFeatures.test_get_borrowed_count) ... ok
test_add_book_success (test_library.TestSprint1.test_add_book_success) ... ok
test_add_duplicate_book_raises_error (test_library.TestSprint1.test_add_duplicate_book_raises_error) ... ok
test_add_multiple_books (test_library.TestSprint1.test_add_multiple_books) ... ok
test_borrow_available_book (test_library.TestSprint2.test_borrow_available_book) ... ok
test_borrow_nonexistent_book_raises_error (test_library.TestSprint2.test_borrow_nonexistent_book_raises_error) ... ok
test_borrow_unavailable_book_raises_error (test_library.TestSprint2.test_borrow_unavailable_book_raises_error) ... ok
test_multiple_borrow_return_cycle (test_library.TestSprint2.test_multiple_borrow_return_cycle) ... ok
test_return_book_updates_status (test_library.TestSprint2.test_return_book_updates_status) ... ok
test_return_nonexistent_book_raises_error (test_library.TestSprint2.test_return_nonexistent_book_raises_error) ... ok
test_report_contains_book_entries (test_library.TestSprint3.test_report_contains_book_entries) ... ok
test_report_contains_header (test_library.TestSprint3.test_report_contains_header) ... ok
test_report_shows_borrowed_status (test_library.TestSprint3.test_report_shows_borrowed_status) ... ok
test_report_with_empty_library (test_library.TestSprint3.test_report_with_empty_library) ... ok
test_report_with_multiple_books (test_library.TestSprint3.test_report_with_multiple_books) ... ok

----------------------------------------------------------------------
Ran 17 tests in 0.001s

OK
saurabhsati@Saurabhs-MacBook-Air library-se % 
```
