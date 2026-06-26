# 📚 BookWise - Library Management System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Project](https://img.shields.io/badge/Project-Terminal%20Application-orange)

BookWise is a terminal-based Library Management System developed in Python as my **first major programming project** during Class 11. The project was built to simulate the core operations of a library, including book management, borrowing, returning, authentication, and record maintenance.

Although this project reflects my early programming experience, I have preserved it with only minimal repository cleanup to document my learning journey and programming progression.

---

# Features

### Library Management

* Add books to the library
* Remove books
* View available books
* Maintain library records

### Student Operations

* Borrow books
* Return borrowed books
* View issued books

### Authentication

* Library manager login
* Password management
* Restricted administrative operations

### Data Management

* Persistent storage using text files
* Issue history
* Return history
* Book availability records

---

# Project Structure

```text
BookWise
│
├── library/
│   ├── data/
│   │   ├── booklist.txt
│   │   ├── issue_list.txt
│   │   ├── return_list.txt
│   │   └── security/
│   ├── lib_sys/
│   │   ├── auth_manager.py
│   │   ├── library.py
│   │   ├── student.py
│   │   ├── lib_manager.py
│   │   └── change_password.py
│   └── main.py
│
├── LICENSE
└── README.md
```

---

# Technologies Used

* Python
* Object-Oriented Programming
* File Handling
* Modular Programming

---

# Learning Outcomes

While developing this project, I learned and practiced:

* Working with multiple Python modules
* Organizing medium-sized projects
* Object-Oriented Programming fundamentals
* File handling
* Authentication systems
* User input validation
* Separation of program responsibilities

---

# Future Improvements

If this project were to be rebuilt today, possible improvements would include:

* Secure password hashing using bcrypt
* Database integration (SQLite/MySQL)
* Improved project architecture
* Better exception handling
* Cross-platform file path handling
* Enhanced input validation
* Rich terminal interface

---

# Project Status

This repository is maintained as an archive of my early Python learning and is not actively developed.

---

# Author

**Shaurya Garg**

Computer Science Engineering Student

Interested in Backend Development, Systems Programming, Compiler Design, Operating Systems, and Software Internals.
