from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect('database.db')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT
    )
    ''')

    conn.close()


# Home Page
@app.route('/')
def home():
    return render_template('form.html')


# Add User
@app.route('/add', methods=['POST'])
def add_user():

    name = request.form.get('name')
    email = request.form.get('email')

    conn = sqlite3.connect('database.db')

    conn.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (name, email)
    )

    conn.commit()
    conn.close()

    return 'User added successfully'


# Display Users
@app.route('/users')
def users():

    conn = sqlite3.connect('database.db')

    cursor = conn.execute("SELECT * FROM users")

    data = cursor.fetchall()

    conn.close()

    return render_template('users.html', users=data)

@app.route('/index')
def index():
    students = [
        "Anju","anna","Manju"
    ]
    return render_template('index.html',students=students)


# Initialize DB
init_db()




if __name__ == '__main__':
    app.run(debug=True)

