import sqlite3
from helpers import hash_password

DATABASE = 'sistema_tareas.db'

def get_connection():
    return sqlite3.connect(DATABASE)

def _ensure_default_user(conn):

    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM usuarios WHERE usuario = ?', ('gustavo_baranda',))
        if cursor.fetchone() is None:
            pwd = 'Prueba123!'
            hashed = hash_password(pwd)
            cursor.execute('INSERT INTO usuarios (usuario, contraseña) VALUES (?, ?)', ('gustavo_baranda', hashed))
            conn.commit()
    except Exception:

        pass

def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT UNIQUE NOT NULL,
            contraseña TEXT NOT NULL,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER,
            titulo TEXT NOT NULL,
            descripcion TEXT,
            completada BOOLEAN DEFAULT FALSE,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        )
    ''')

    conn.commit()

    _ensure_default_user(conn)

    conn.close()
