from flask import Flask, render_template, request, jsonify
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

# Database setup - use persistent volume on Fly.io
# On Fly.io, use /data directory which is mounted as a persistent volume
# Locally, use the current directory
if os.path.exists('/data'):
    # Running on Fly.io with volume mount
    DATABASE_PATH = '/data'
else:
    # Running locally
    DATABASE_PATH = '.'
DATABASE = os.path.join(DATABASE_PATH, 'todos.db')

def init_db():
    """Initialize the database with todos table"""
    # Ensure the database directory exists
    db_dir = os.path.dirname(DATABASE)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/api/todos', methods=['GET'])
def get_todos():
    """Get all todos"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('SELECT * FROM todos ORDER BY created_at DESC')
    todos = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(todos)

@app.route('/api/todos', methods=['POST'])
def create_todo():
    """Create a new todo"""
    data = request.json
    if not data:
        return jsonify({'error': 'Invalid JSON data'}), 400
    
    task = data.get('task', '').strip()
    
    if not task:
        return jsonify({'error': 'Task cannot be empty'}), 400
    
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('INSERT INTO todos (task) VALUES (?)', (task,))
    todo_id = c.lastrowid
    conn.commit()
    
    # Fetch the created todo
    c.execute('SELECT * FROM todos WHERE id = ?', (todo_id,))
    todo = dict(c.fetchone())
    conn.close()
    
    return jsonify(todo), 201

@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update a todo (task text or completion status)"""
    data = request.json
    if not data:
        return jsonify({'error': 'Invalid JSON data'}), 400
    
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    # Check if todo exists
    c.execute('SELECT * FROM todos WHERE id = ?', (todo_id,))
    todo = c.fetchone()
    if not todo:
        conn.close()
        return jsonify({'error': 'Todo not found'}), 404
    
    # Update fields
    if 'task' in data:
        task = data['task'].strip()
        if not task:
            conn.close()
            return jsonify({'error': 'Task cannot be empty'}), 400
        c.execute('UPDATE todos SET task = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?', 
                 (task, todo_id))
    
    if 'completed' in data:
        c.execute('UPDATE todos SET completed = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?', 
                 (1 if data['completed'] else 0, todo_id))
    
    conn.commit()
    
    # Fetch updated todo
    c.execute('SELECT * FROM todos WHERE id = ?', (todo_id,))
    updated_todo = dict(c.fetchone())
    conn.close()
    
    return jsonify(updated_todo)

@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a todo"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    # Check if todo exists
    c.execute('SELECT id FROM todos WHERE id = ?', (todo_id,))
    if not c.fetchone():
        conn.close()
        return jsonify({'error': 'Todo not found'}), 404
    
    c.execute('DELETE FROM todos WHERE id = ?', (todo_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Todo deleted successfully'}), 200

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 8080))
    app.run(debug=False, host='0.0.0.0', port=port)

