# 📚 Magazine Domain Code Challenge

This project models a simple **Magazine publishing domain** using Python classes.  
It includes classes for **Author**, **Magazine**, and **Article**, along with relationships between them.  
All code is **fully tested** with `pytest` and follows Object-Oriented Programming principles.

---

## 🚀 Features

- **Author** can write multiple articles for different magazines.
- **Magazine** has a category and can contain many articles by various authors.
- **Article** links an Author to a Magazine with a title.
- Methods to:
  - List all magazines by an author.
  - Get all authors for a magazine.
  - Retrieve all article titles.
  - Find magazines by category.
- Data validation to ensure consistency.

---

## 📂 Project Structure

Magazine-domain/
│
├── lib/
│ ├── init.py
│ ├── article.py # Article class
│ ├── author.py # Author class
│ ├── magazine.py # Magazine class
│ ├── debug.py # Debug / sample usage script
│
├── test/
│ ├── init.py
│ ├── test_article.py
│ ├── test_author.py
│ ├── test_magazine.py
│
├── README.md # Project