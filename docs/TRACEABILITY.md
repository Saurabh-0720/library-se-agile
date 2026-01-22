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

