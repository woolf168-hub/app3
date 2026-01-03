# Todo List App

A responsive todo list application built with Flask and SQLite.

## Summary

This is a full-stack web application for managing your daily tasks. The app features a modern, responsive user interface with smooth animations and provides full CRUD (Create, Read, Update, Delete) functionality for managing todos. All data is persisted in a SQLite database, making it lightweight and easy to deploy.

### Tech Stack

**Backend:**
- Flask 3.0.0 - Python web framework
- SQLite - Lightweight database
- Python 3.14.2+

**Frontend:**
- HTML5 - Structure
- CSS3 - Responsive styling with animations
- Vanilla JavaScript (ES6+) - No frameworks, pure JavaScript with Fetch API

**Architecture:**
- RESTful API design
- Client-server architecture
- JSON-based communication

## Features

- ✅ Add new tasks
- ✏️ Edit existing tasks
- 🗑️ Delete tasks
- ☑️ Mark tasks as complete/incomplete
- 📱 Fully responsive design
- 💾 SQLite database for data persistence

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Open your browser:**
   Navigate to `http://localhost:5000`

The SQLite database (`todos.db`) will be created automatically on first run.

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Steps

1. Clone or download this repository
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the App

1. Start the Flask server:
   ```bash
   python app.py
   ```

2. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

The server will run on `http://0.0.0.0:5000` (accessible from localhost).

## Usage

- **Add Task**: Type a task in the input field and click "Add Task" or press Enter
- **Complete Task**: Click the checkbox next to a task to mark it as complete
- **Edit Task**: Click the "Edit" button to modify a task
- **Delete Task**: Click the "Delete" button to remove a task

## API Endpoints

The app provides a RESTful API for managing todos:

- `GET /api/todos` - Retrieve all todos
- `POST /api/todos` - Create a new todo (requires JSON body: `{"task": "Your task here"}`)
- `PUT /api/todos/<id>` - Update a todo (requires JSON body: `{"task": "Updated task"}` or `{"completed": true}`)
- `DELETE /api/todos/<id>` - Delete a todo

All responses are in JSON format.

## Database

The app uses SQLite and automatically creates a `todos.db` file in the project directory on first run. The database includes the following fields:

- `id`: Unique identifier (INTEGER PRIMARY KEY)
- `task`: Task description (TEXT)
- `completed`: Completion status (INTEGER, 0 or 1)
- `created_at`: Timestamp when task was created (TIMESTAMP)
- `updated_at`: Timestamp when task was last updated (TIMESTAMP)

## Project Structure

```
App2/
├── app.py              # Flask backend
├── templates/
│   └── index.html     # Frontend HTML
├── static/
│   ├── style.css      # Responsive CSS
│   └── script.js      # Frontend JavaScript
├── requirements.txt   # Python dependencies
├── README.md         # This file
└── todos.db          # SQLite database (created automatically)
```
