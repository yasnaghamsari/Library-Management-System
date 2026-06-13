# Library Management System 📚

A modular, in-memory backend system built with Python to demonstrate advanced Object-Oriented Programming (OOP) principles, including Abstraction, Polymorphism, Encapsulation, and Composition.

## 📂 Project Structure

    library_project/
    ├── core/
    │   ├── __init__.py
    │   ├── exceptions.py     # Custom error classes
    │   ├── models.py         # Entities (User, Book, EBook, BorrowRecord)
    │   └── engine.py         # Business logic (Library, Catalog)
    ├── tests/
    │   ├── __init__.py       # Package marker
    │   └── test_library.py   # Unit tests
    ├── .gitignore            # Git ignore rules
    ├── main.py               # Entry point script
    └── README.md

## ✨ Key Features
- **Polymorphism:** Handles both Physical and Digital (E-Book) items seamlessly.
- **Encapsulation:** Dynamic calculation of late fees.
- **Error Handling:** Custom exceptions for business logic (e.g., `LimitReachedError`).
- **Test-Driven:** Includes unit tests for core functionalities.

## 🚀 How to Run

**1. Run the main demonstration script:**
```bash
python main.py