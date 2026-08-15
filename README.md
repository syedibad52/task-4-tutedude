# Git & GitHub DevOps Assignment

## 🔗 GitHub Repository Link
**https://github.com/syedibad52/task-4-tutedude**

## 📌 Student Info
- **Name:** Syed Ibad
- **GitHub Username:** syedibad52
- **Assignment:** Git & GitHub — DevOps

---

## Project Overview

This is a **Flask web application** that demonstrates the full Git workflow including SSH setup, branching, merging, conflict resolution, sequential commits, git reset, and rebasing.

### Features
- **JSON API** (`/api`): Returns product data from `data.json`
- **Contact Form** (`/`): Submits data to MongoDB Atlas
- **To-Do Page** (`/todo`): Frontend form with Item Name, Description, ID, UUID, Hash
- **To-Do API** (`/submittodoitem`): Backend route storing to-do items in MongoDB

### Project Structure
```
task-4-tutedude/
├── app.py                  # Flask application (all routes)
├── data.json               # Backend data for /api
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore
├── Documentation.md        # Full assignment documentation
├── README.md               # This file
├── static/
│   └── style.css           # Stylesheet
└── templates/
    ├── index.html           # Contact form page
    ├── success.html         # Success page
    └── todo.html            # To-Do item form
```

### Branches
| Branch | Purpose |
|--------|---------|
| `main` | Production branch with all merged features |
| `Tutedude` | Initial Flask project files (Task 1) |
| `Tutedude_new` | Updated JSON data (Task 2) |
| `master_1` | To-Do page frontend + sequential field additions (Task 3 & 4) |
| `master_2` | Backend `/submittodoitem` API (Task 3) |

### Setup & Run
```bash
git clone git@github.com:syedibad52/task-4-tutedude.git
cd task-4-tutedude
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env       # Edit with your MongoDB URI
python app.py
```

Visit `http://127.0.0.1:5000/`
