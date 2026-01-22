# Traceability Matrix - Library Book Management System

## Purpose
This document provides traceability between user stories, implementation (code), test cases, and releases (git tags). It ensures that every requirement is implemented, tested, and delivered in a specific sprint.

---

## Sprint 1: Book Registration (Tag: v0.1)

| User Story ID | User Story | Code Implementation | Test Case(s) | Git Tag |
|---------------|------------|---------------------|--------------|---------|
| US-001 | Add Books to Library | `library.py::Library.add_book()` | `test_library.py::TestSprint1::test_add_book_success` | v0.1 |
| US-001 | Add Books to Library | `library.py::Library.__init__()` | `test_library.py::TestSprint1::test_add_multiple_books` | v0.1 |
| US-002 | Prevent Duplicate Book IDs | `library.py::Library.add_book()` | `test_library.py::TestSprint1::test_add_duplicate_book_raises_error` | v0.1 |

**Sprint 1 Summary:**
- **Features Delivered:** Book registration system with duplicate prevention
- **Code Files Modified:** `src/library.py`
- **Test Files Modified:** `tests/test_library.py`
- **Tests Written:** 3 test cases
- **Branch:** `feature/sprint-1`
- **Release Tag:** `v0.1`

---

## Sprint 2: Borrow and Return Books (Tag: v0.2)

| User Story ID | User Story | Code Implementation | Test Case(s) | Git Tag |
|---------------|------------|---------------------|--------------|---------|
| US-003 | Borrow Available Books | `library.py::Library.borrow_book()` | `test_library.py::TestSprint2::test_borrow_available_book` | v0.2 |
| US-004 | Prevent Borrowing Unavailable Books | `library.py::Library.borrow_book()` | `test_library.py::TestSprint2::test_borrow_unavailable_book_raises_error` | v0.2 |
| US-004 | Prevent Borrowing Unavailable Books | `library.py::Library.borrow_book()` | `test_library.py::TestSprint2::test_borrow_nonexistent_book_raises_error` | v0.2 |
| US-005 | Return Borrowed Books | `library.py::Library.return_book()` | `test_library.py::TestSprint2::test_return_book_updates_status` | v0.2 |
| US-005 | Return Borrowed Books | `library.py::Library.return_book()` | `test_library.py::TestSprint2::test_return_nonexistent_book_raises_error` | v0.2 |
| US-005 | Return Borrowed Books | `library.py::Library.return_book()` | `test_library.py::TestSprint2::test_multiple_borrow_return_cycle` | v0.2 |

**Sprint 2 Summary:**
- **Features Delivered:** Book borrowing and return functionality
- **Code Files Modified:** `src/library.py`
- **Test Files Modified:** `tests/test_library.py`
- **Tests Written:** 6 test cases
- **Branch:** `feature/sprint-2`
- **Release Tag:** `v0.2`

---

## Sprint 3: Library Reports (Tag: v0.3)

| User Story ID | User Story | Code Implementation | Test Case(s) | Git Tag |
|---------------|------------|---------------------|--------------|---------|
| US-006 | View Library Status Report | `library.py::Library.generate_report()` | `test_library.py::TestSprint3::test_report_contains_header` | v0.3 |
| US-006 | View Library Status Report | `library.py::Library.generate_report()` | `test_library.py::TestSprint3::test_report_contains_book_entries` | v0.3 |
| US-006 | View Library Status Report | `library.py::Library.generate_report()` | `test_library.py::TestSprint3::test_report_shows_borrowed_status` | v0.3 |
| US-006 | View Library Status Report | `library.py::Library.generate_report()` | `test_library.py::TestSprint3::test_report_with_empty_library` | v0.3 |
| US-006 | View Library Status Report | `library.py::Library.generate_report()` | `test_library.py::TestSprint3::test_report_with_multiple_books` | v0.3 |
| US-007 | Track Library Statistics | `library.py::Library.get_book_count()` | `test_library.py::TestAdditionalFeatures::test_get_book_count` | v0.3 |
| US-007 | Track Library Statistics | `library.py::Library.get_available_count()` | `test_library.py::TestAdditionalFeatures::test_get_available_count` | v0.3 |
| US-007 | Track Library Statistics | `library.py::Library.get_borrowed_count()` | `test_library.py::TestAdditionalFeatures::test_get_borrowed_count` | v0.3 |

**Sprint 3 Summary:**
- **Features Delivered:** Library status report and statistics
- **Code Files Modified:** `src/library.py`
- **Test Files Modified:** `tests/test_library.py`
- **Tests Written:** 8 test cases
- **Branch:** `feature/sprint-3`
- **Release Tag:** `v0.3`

---

## Overall Traceability Summary

| Sprint | User Stories | Code Functions | Test Cases | Git Tag | Status |
|--------|--------------|----------------|------------|---------|--------|
| Sprint-1 | 2 | 2 | 3 | v0.1 | ✅ Complete |
| Sprint-2 | 3 | 2 | 6 | v0.2 | ✅ Complete |
| Sprint-3 | 2 | 4 | 8 | v0.3 | ✅ Complete |
| **Total** | **7** | **8** | **17** | **3** | ✅ **Complete** |

---

## Coverage Analysis

### Requirements Coverage
- **Total User Stories:** 7
- **Implemented User Stories:** 7
- **Coverage:** 100%

### Test Coverage
- **Total Functions:** 8
- **Functions with Tests:** 8
- **Coverage:** 100%

### Release Coverage
- **Total Sprints:** 3
- **Tagged Releases:** 3
- **Coverage:** 100%

---

## Change History

| Date | Sprint | Changes | Updated By |
|------|--------|---------|------------|
| 09-01-2026 | Sprint-1 | Initial traceability for book registration | Student |
| 09-01-2026 | Sprint-2 | Added borrow/return traceability | Student |
| 09-01-2026 | Sprint-3 | Added report generation traceability | Student |