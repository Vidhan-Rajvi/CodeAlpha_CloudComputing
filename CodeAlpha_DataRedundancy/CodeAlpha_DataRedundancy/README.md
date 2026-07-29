<div align="center">

# 🛡️ CodeAlpha Data Redundancy Removal System — Task 1

### Cloud-based Duplicate Detection & Prevention System

[![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat&logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-black?style=flat&logo=flask)](https://flask.palletsprojects.com)
[![SQLite](https://img.shields.io/badge/SQLite-Database-lightblue?style=flat&logo=sqlite)](https://sqlite.org)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat&logo=bootstrap)](https://getbootstrap.com)

</div>

---

## 📌 About This Project

This is **Task 1** of the CodeAlpha Cloud Computing Internship — a premium cloud-based system that intelligently identifies, classifies, and prevents duplicate data entries from entering the database. Built with Flask, SQLite, and a stunning glassmorphism UI.

---

## 📸 Screenshots

### 🏠 Dashboard
![Dashboard](screenshots/dashboard.png)

### ✅ Unique Record Added
![Unique Added](screenshots/unique-added.png)

### ❌ Duplicate Detected
![Duplicate Detected](screenshots/duplicate-detected.png)

### 📋 Records Table
![Records](screenshots/records.png)

---

## ✨ Features

### Core Detection Features
- ✅ Exact Duplicate Detection — Validates unique Email and Phone combinations
- ✅ Real-time Validation — Checks before any insert reaches the database
- ✅ Rejection Log — All blocked entries are saved with the conflict reason (Email, Phone, or Both)

### Dashboard & UI
- ✅ Live Stats Dashboard — Total Records, Duplicates Blocked, Today's Count
- ✅ Chart.js Activity Graph — Visual representation of data entries
- ✅ Records Table — View all accepted unique entries with pagination (10 per page)
- ✅ Search Functionality — Easily search through records
- ✅ Edit & Delete Records — Full CRUD capabilities with conflict checking on edits
- ✅ Glassmorphism Premium UI — Modern, responsive design

### Backend & API
- ✅ Flask-SQLAlchemy — Robust SQLite Database ORM
- ✅ Live API Endpoint (`/api/check`) — For real-time duplicate checking
- ✅ CSV Export — Export all clean records to a CSV file

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python, Flask 3.0 |
| **Database** | SQLite, SQLAlchemy ORM |
| **Frontend** | HTML5, CSS3, Chart.js, Font Awesome |
| **Authentication** | Werkzeug password hashing |
| **Production** | Gunicorn WSGI Server |

---

## 📁 Project Structure

```
CodeAlpha_DataRedundancy/
│
├── app.py                  # Main Flask application & routes
├── models.py               # SQLAlchemy database models
├── requirements.txt        # Python dependencies
├── run_app.bat             # Auto-setup and run script (Windows)
├── .gitignore
├── README.md
│
├── templates/              # HTML Templates
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── add_record.html
│   ├── records.html
│   ├── edit_record.html
│   └── duplicate_log.html
│
├── static/
│   └── style.css           # Custom glassmorphism styles
│
└── screenshots/
    ├── dashboard.png
    ├── duplicate-detected.png
    ├── unique-added.png
    └── records.png
```

---

## 🚀 Installation & Setup

### Step 1 — Run the Setup Script (Easiest)
If you are on Windows, simply double-click or run:
```bash
.\run_app.bat
```
*This will automatically create a virtual environment, install dependencies, and start the server.*

### Or Manual Setup:

**1. Create Virtual Environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / Mac
python -m venv venv
source venv/bin/activate
```

**2. Install Dependencies**
```bash
pip install -r requirements.txt
```

**3. Run Application**
```bash
python app.py
```

### Step 4 — Open in Browser
```
http://127.0.0.1:5000
```

**Default Login:** `admin` / `admin123`

---

## 📦 Dependencies

```
Flask==3.0.3
Flask-SQLAlchemy==3.1.1
Werkzeug==3.0.3
gunicorn==23.0.0
```

---

## 👨‍💻 Author

**VIDHAN RAJVI** — CodeAlpha Cloud Computing Intern

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://linkedin.com/in/vidhan-rajvi05)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat&logo=github)](https://github.com/Vidhan-Rajvi)

---

## 📜 License

Submitted as part of **CodeAlpha Cloud Computing Internship — Task 1: Data Redundancy Removal System**

© 2026 Vidhan Rajvi — All Rights Reserved.

