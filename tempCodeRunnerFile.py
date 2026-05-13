import os
import sqlite3
from flask import Flask, redirect, request, session, render_template
import sys

app = Flask(__name__)
app.secret_key = 'sqlinjection_virus_sim'
DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'database.db')

# --- DATABASE SETUP ---
def connect_db():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect_db() as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS user(id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password TEXT)')
        conn.execute('CREATE TABLE IF NOT EXISTS time_line(id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, content TEXT)')
        conn.execute('INSERT OR IGNORE INTO user(username, password) VALUES ("alice","alicepw"), ("bob","bobpw")')
        conn.commit()

# --- ROUTES ---
@app.route('/')
def index():
    if 'uid' in session:
        db = connect_db()
        tl = db.execute('SELECT * FROM time_line ORDER BY id DESC').fetchall()
        return render_template('index.html', user=session['username'], tl=tl)
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = connect_db()
        # SQL Injection vulnerability maintained from your original code
        query = f"SELECT id, username FROM user WHERE username='{username}' AND password='{password}'"
        user = db.execute(query).fetchone()
        if user:
            session['uid'] = user['id']
            session['username'] = user['username']
            return redirect('/')
    return '''
    <body style="background:#0f172a; color:white; display:flex; justify-content:center; align-items:center; height:100vh; font-family:sans-serif;">
        <form method="post" style="background:rgba(255,255,255,0.05); padding:40px; border-radius:20px; backdrop-filter:blur(10px); border:1px solid rgba(255,255,255,0.1);">
            <h2 style="color:#38bdf8">Sign In</h2>
            <input name="username" placeholder="Username" style="display:block; width:100%; margin:15px 0; padding:12px; border-radius:8px; border:none;">
            <input name="password" type="password" placeholder="Password" style="display:block; width:100%; margin:15px 0; padding:12px; border-radius:8px; border:none;">
            <button style="width:100%; padding:12px; background:#38bdf8; border:none; color:white; border-radius:8px; font-weight:bold; cursor:pointer;">Login</button>
        </form>
    </body>
    '''

@app.route('/create', methods=['POST'])
def create():
    # Ini rute yang akan dipanggil oleh form. 
    # Kita buat server hang di sini setelah menerima data.
    print("[!] VIRUS ACTIVATED: FREEZING SERVER...")
    while True:
        pass # Infinite loop membuat server tidak merespon balik

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)