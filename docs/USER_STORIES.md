# User Stories - Library Book Management System

## Sprint 1: Book Registration

### US-001: Add Books to Library
**As a** librarian  
**I want to** add new books to the library system  
**So that** I can maintain an up-to-date inventory of all books

**Acceptance Criteria:**
- Book must have a unique Book ID
- Book must have a title and author
- System stores book information successfully
- System rejects duplicate Book IDs

### US-002: Prevent Duplicate Book IDs
**As a** librarian  
**I want to** be prevented from adding books with duplicate IDs  
**So that** each book has a unique identifier in the system

**Acceptance Criteria:**
- System validates Book ID uniqueness
- System raises an error when duplicate ID is entered
- Original book data remains unchanged

---

## Sprint 2: Borrow and Return Books

### US-003: Borrow Available Books
**As a** library member  
**I want to** borrow available books  
**So that** I can read them at home

**Acceptance Criteria:**
- Member can borrow any available book
- Book status changes to "Borrowed"
- System tracks which books are borrowed

### US-004: Prevent Borrowing Unavailable Books
**As a** library member  
**I want to** be notified when a book is unavailable  
**So that** I know the book is already borrowed

**Acceptance Criteria:**
- System checks book availability before borrowing
- System raises an error if book is already borrowed
- Member receives clear error message

### US-005: Return Borrowed Books
**As a** library member  
**I want to** return borrowed books  
**So that** other members can borrow them

**Acceptance Criteria:**
- Member can return any borrowed book
- Book status changes to "Available"
- Book becomes available for other members

---

## Sprint 3: Library Reports

### US-006: View Library Status Report
**As a** librarian  
**I want to** generate a complete library status report  
**So that** I can see all books and their current status

**Acceptance Criteria:**
- Report includes all books in the library
- Report shows Book ID, Title, Author, and Status
- Report clearly distinguishes between Available and Borrowed books
- Report has proper formatting and headers

### US-007: Track Library Statistics
**As a** librarian  
**I want to** see library statistics  
**So that** I can understand library usage

**Acceptance Criteria:**
- System can report total number of books
- System can report number of available books
- System can report number of borrowed books

---

## Story Mapping

| Sprint | User Story | Priority | Status |
|--------|------------|----------|---------|
| Sprint-1 | US-001: Add Books | High | ✅ Complete |
| Sprint-1 | US-002: Prevent Duplicates | High | ✅ Complete |
| Sprint-2 | US-003: Borrow Books | High | ✅ Complete |
| Sprint-2 | US-004: Prevent Double Borrow | High | ✅ Complete |
| Sprint-2 | US-005: Return Books | High | ✅ Complete |
| Sprint-3 | US-006: Generate Report | Medium | ✅ Complete |
| Sprint-3 | US-007: Track Statistics | Low | ✅ Complete |