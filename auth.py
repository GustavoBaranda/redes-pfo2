from flask import session
from db import get_connection
from helpers import verify_password

def get_user_by_credentials(usuario, contraseña):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, usuario, contraseña FROM usuarios WHERE usuario = ?', (usuario,))
    user = cursor.fetchone()
    conn.close()

    if user and verify_password(user[2], contraseña):
        return {'id': user[0], 'usuario': user[1], 'stored_password': user[2]}
    return None

def migrate_password_hash(user_id: int, new_hash: str):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('UPDATE usuarios SET contraseña = ? WHERE id = ?', (new_hash, user_id))
        conn.commit()
    except Exception:
        pass
    finally:
        try:
            conn.close()
        except Exception:
            pass

def set_session_user(user):
    try:
        session['user_id'] = user['id']
        session['usuario'] = user['usuario']
    except Exception:
        pass
