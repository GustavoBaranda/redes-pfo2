from flask import request, jsonify, redirect, url_for
from datetime import datetime
from helpers import get_request_data, get_value_from_data, hash_password, extract_credentials
from auth import get_user_by_credentials, migrate_password_hash, set_session_user
from db import get_connection


def register(app):
    @app.route('/registro', methods=['POST'])
    def registro():
        try:
            data = get_request_data()

            usuario = get_value_from_data(data, 'usuario', 'user')
            contraseña = get_value_from_data(data, 'contraseña', 'contrasena', 'password', 'pass')

            if not usuario or not contraseña:
                return jsonify({'error': 'Datos incompletos', 'mensaje': 'Se requieren los campos: usuario, contraseña (o password)'}), 400

            if len(usuario) < 3:
                return jsonify({'error': 'El usuario debe tener al menos 3 caracteres'}), 400

            if len(contraseña) < 4:
                return jsonify({'error': 'La contraseña debe tener al menos 4 caracteres'}), 400

            contraseña_hash = hash_password(contraseña)

            conn = get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute('INSERT INTO usuarios (usuario, contraseña) VALUES (?, ?)', (usuario, contraseña_hash))
                conn.commit()
                return jsonify({'mensaje': 'Usuario registrado exitosamente','usuario': usuario,'fecha_registro': datetime.now().strftime('%Y-%m-%d %H:%M:%S')}), 201
            except Exception as e:
                import sqlite3 as _sqlite
                if isinstance(e, _sqlite.IntegrityError):
                    return jsonify({'error': 'El usuario ya existe'}), 409
                return jsonify({'error': 'Error al registrar usuario', 'detalle': str(e)}), 500
            finally:
                conn.close()
        except Exception as e:
            return jsonify({'error': 'Error interno del servidor', 'detalle': str(e)}), 500

    @app.route('/signup', methods=['POST'])
    def signup():
        try:
            data = get_request_data()
            usuario, contraseña = extract_credentials(data)

            if not usuario or not contraseña:
                return jsonify({'error': 'Datos incompletos', 'mensaje': 'Se requieren los campos: usuario y contraseña'}), 400

            if len(usuario) < 3:
                return jsonify({'error': 'El usuario debe tener al menos 3 caracteres'}), 400

            if len(contraseña) < 4:
                return jsonify({'error': 'La contraseña debe tener al menos 4 caracteres'}), 400

            contraseña_hash = hash_password(contraseña)

            conn = get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute('INSERT INTO usuarios (usuario, contraseña) VALUES (?, ?)', (usuario, contraseña_hash))
                conn.commit()
                return jsonify({'mensaje': 'Usuario registrado exitosamente','usuario': usuario,'fecha_registro': datetime.now().strftime('%Y-%m-%d %H:%M:%S')}), 201
            except Exception as e:
                import sqlite3 as _sqlite
                if isinstance(e, _sqlite.IntegrityError):
                    return jsonify({'error': 'El usuario ya existe'}), 409
                return jsonify({'error': 'Error al registrar usuario', 'detalle': str(e)}), 500
            finally:
                conn.close()
        except Exception as e:
            return jsonify({'error': 'Error interno del servidor', 'detalle': str(e)}), 500

    @app.route('/login', methods=['POST'])
    def login():
        try:
            data = get_request_data()
            usuario = get_value_from_data(data, 'usuario', 'user')
            contraseña = get_value_from_data(data, 'contraseña', 'contrasena', 'password', 'pass')

            if not usuario or not contraseña:
                return jsonify({'error': 'Datos incompletos', 'mensaje': 'Se requieren los campos: usuario, contraseña (o password)'}), 400

            user = get_user_by_credentials(usuario, contraseña)
            if user:
                stored = user.get('stored_password')
                try:
                    from werkzeug.security import check_password_hash
                    if not check_password_hash(stored, contraseña):
                        new_hash = hash_password(contraseña)
                        migrate_password_hash(user['id'], new_hash)
                except Exception:
                    pass

                set_session_user(user)
                return jsonify({'mensaje': 'Inicio de sesión exitoso','usuario': user['usuario'],'usuario_id': user['id'],'fecha_login': datetime.now().strftime('%Y-%m-%d %H:%M:%S')}), 200
            return jsonify({'error': 'Credenciales inválidas'}), 401
        except Exception as e:
            return jsonify({'error': 'Error interno del servidor', 'detalle': str(e)}), 500

    @app.route('/signin', methods=['POST'])
    def signin():
        try:
            data = get_request_data()
            usuario, contraseña = extract_credentials(data)

            if not usuario or not contraseña:
                return jsonify({'error': 'Datos incompletos', 'mensaje': 'Se requieren los campos: usuario y contraseña'}), 400

            user = get_user_by_credentials(usuario, contraseña)
            if user:
                stored = user.get('stored_password')
                try:
                    from werkzeug.security import check_password_hash
                    if not check_password_hash(stored, contraseña):
                        new_hash = hash_password(contraseña)
                        migrate_password_hash(user['id'], new_hash)
                except Exception:
                    pass

                set_session_user(user)
                return jsonify({'mensaje': 'Inicio de sesión exitoso','usuario': user['usuario'],'usuario_id': user['id'],'fecha_login': datetime.now().strftime('%Y-%m-%d %H:%M:%S')}), 200
            return jsonify({'error': 'Credenciales inválidas'}), 401
        except Exception as e:
            return jsonify({'error': 'Error interno del servidor', 'detalle': str(e)}), 500

    @app.route('/sigin', methods=['POST'])
    def sigin_alias():

        return signin()

    @app.route('/signout', methods=['GET', 'POST'])
    def signout():
        try:
            from flask import session as _session
            _session.pop('user_id', None)
            _session.pop('usuario', None)
        except Exception:
            pass
        if request.method == 'GET':
            return redirect(url_for('home'))
        return jsonify({'mensaje': 'Sesión cerrada'}), 200
