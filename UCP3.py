import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_Music = "music.db"

def connectdb():
    conn = sqlite3.connect(DB_Music)
    conn.row_factory = sqlite3.Row
    return conn

def init_db_Lagu():
    conn = connectdb()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS MUSIC (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul VARCHAR(100) NOT NULL,
            rilis VARCHAR(100) NOT NULL
        )
""")
    conn.commit()
    conn.close()

def init_db_Penyanyi():
    conn = connectdb()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS MUSIC (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            penyanyi VARCHAR(100) NOT NULL,
            genre VARCHAR(100)
        )
""")
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = connectdb()
    music = conn.execute("SELECT * FROM music"). fetchall()
    conn.close()
    return render_template('index.html', music=music)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        judul = request.form['judul']
        penyanyi = request.form['penyanyi']
        rilis = request.form['rilis']
        genre = request.form['genre']
        conn = connectdb()
        conn.execute(
            "INSERT INTO music (judul, penulis, rilis, genre) VALUES (?,?,?,?)",
            (judul, penyanyi, rilis, genre)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    music = conn.execute(
        "SELECT * FROM music WHERE id = ?", (id,)
    ).fetchone()

    if not music:
        return "judul tidak ditemukan", 404
    
    if request.method == 'POST':
        judul = request.form['judul']
        penyanyi = request.form['penulis']
        rilis = request.form['rilis']
        genre = request.form['genre']
        conn.execute(
            "UPDATE music SET judul = ?, penyanyi = ?, rilis = ?, genre = ? WHERE id = ?",
            (judul, penyanyi, rilis, genre, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('edit.html', music=music)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute("DELETE FROM music WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == "__main__":
    init_db_Lagu()
    app.run(host="0,0,0,0", port=5000, debug=True)

if __name__ == "__main__":
    init_db_Penyanyi()
    app.run(host="0,0,0,0", port=5000, debug=True)
    