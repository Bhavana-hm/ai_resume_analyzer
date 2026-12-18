import sqlite3
from pathlib import Path
from datetime import datetime
DB=Path(__file__).resolve().parent/'career_lens.db'
def connect():
    con=sqlite3.connect(DB); con.execute('PRAGMA foreign_keys=ON'); return con
def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS analyses (id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT NOT NULL, filename TEXT, quality_score INTEGER, skill_count INTEGER, top_roles TEXT, user_id TEXT DEFAULT 'demo')""")
        con.execute('''CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password_hash TEXT NOT NULL, salt TEXT NOT NULL)''')
def save_analysis(filename,quality,skill_count,roles,user_id='demo'):
    import json
    with connect() as con: con.execute('INSERT INTO analyses(created_at,filename,quality_score,skill_count,top_roles,user_id) VALUES(?,?,?,?,?,?)',(datetime.now().strftime('%Y-%m-%d %H:%M'),filename,int(quality),int(skill_count),json.dumps([r['role'] for r in roles]),user_id))
def get_history(user_id='demo'):
    with connect() as con: return con.execute('SELECT id,created_at,filename,quality_score,skill_count,top_roles FROM analyses WHERE user_id=? ORDER BY id DESC LIMIT 100',(user_id,)).fetchall()
def delete_history(record_id):
    with connect() as con: con.execute('DELETE FROM analyses WHERE id=?',(record_id,))


def register_user(username,password):
    import hashlib, os
    username=username.strip().lower()
    if len(username)<3 or len(password)<8: return False,'Username must be at least 3 characters and password at least 8 characters.'
    salt=os.urandom(16); digest=hashlib.pbkdf2_hmac('sha256',password.encode(),salt,200000).hex()
    try:
        with connect() as con: con.execute('INSERT INTO users(username,password_hash,salt) VALUES(?,?,?)',(username,digest,salt.hex()))
        return True,'Account created. You can now log in.'
    except sqlite3.IntegrityError: return False,'That username already exists.'

def authenticate_user(username,password):
    import hashlib, hmac
    with connect() as con: row=con.execute('SELECT password_hash,salt FROM users WHERE username=?',(username.strip().lower(),)).fetchone()
    if not row: return False
    digest=hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(row[1]),200000).hex()
    return hmac.compare_digest(digest,row[0])
