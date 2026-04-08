# 📚 Library Management System (OOP - Python)

A complete **Library Management System** built using **Object-Oriented Programming (OOP)** concepts in Python.
This project simulates real-world library operations like managing books, members, borrowing, returning, and tracking due dates.

---

## 🚀 Features

### 📖 Book Management

* Add new books to the library
* Track book availability
* Store book details (title, author, ISBN, year)
* Automatic due date assignment

### 👤 Member Management

* Register new members
* Track borrowed books
* Borrow limit system (max 5 books)

### 🔄 Borrow & Return System

* Issue books to members
* Return books
* Due date tracking (14 days default)
* Overdue detection

### 🔍 Search Functionality

* Search books by:

  * Title
  * Author
  * ISBN
* View all available books

### 💾 Data Persistence

* Save data in JSON format
* Load data automatically on start
* Backup-ready structure

### 🖥️ User Interface

* Menu-driven CLI (Command Line Interface)
* Easy to use navigation
* Clean output formatting

---

## 🧠 Concepts Used

This project demonstrates:

* Object-Oriented Programming (OOP)

  * Classes & Objects
  * Encapsulation
  * Abstraction
* File Handling
* JSON Data Storage
* Modular Programming
* Error Handling

---

## 📁 Project Structure

```
week5-library-system/
│── library_system/
│   ├── __init__.py
│   ├── book.py
│   ├── member.py
│   ├── library.py
│   └── main.py
│
│── data/
│   ├── books.json
│   ├── members.json
│   └── backup/
│
│── tests/
│   ├── test_book.py
│   ├── test_member.py
│   └── test_library.py
│
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/library-management-system.git
cd library-management-system
```

### 2️⃣ Run the Project

```bash
python library_system/main.py
```

---

## ▶️ Usage

After running the program, you will see a menu:

```
1. Add Book
2. Register Member
3. Borrow Book
4. Return Book
5. View Books
6. Save & Exit
```

### Example Workflow:

1. Add a book
2. Register a member
3. Borrow the book
4. Return the book

---

## 📊 Sample Output

```
===== LIBRARY MENU =====
1. Add Book
2. Register Member
3. Borrow Book
4. Return Book
5. View Books
6. Save & Exit

Enter choice: 3
Member ID: M001
ISBN: 12345

Book checked out successfully. Due date: 2026-04-20
```

---

## 💾 Data Storage

* Books are stored in: `data/books.json`
* Members are stored in: `data/members.json`

---

## 🧪 Testing

Test files are included in the `tests/` folder.

Run tests manually or extend using `unittest` module.

---

## 🔮 Future Improvements

* GUI using Tkinter / PyQt
* Fine calculation system (₹ per day)
* Admin login system
* Book categories & filters
* Database integration (SQLite/MySQL)

---

## 🤝 Contribution

Contributions are welcome!
Feel free to fork this repo and submit a pull request.

---

## 📜 License

This project is for educational purposes.

---

## 👨‍💻 Author

Sourabh Umre
Python Developer | Student

---

## ⭐ Support

If you like this project:

* ⭐ Star the repository
* 🍴 Fork it
* 📢 Share with others

---
