from flask import Flask, jsonify, redirect, url_for, request, session
from datetime import datetime
from db import init_db, get_connection
from helpers import get_request_data, get_value_from_data, hash_password
from auth import get_user_by_credentials, migrate_password_hash, set_session_user

def register_routes(app: Flask):
    @app.route('/')
    def home():
        html = '''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Sistema de Gestión de Tareas</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-gray-50 text-gray-800">
        <main class="max-w-4xl mx-auto p-6">
            <header class="mb-6">
                <h1 class="text-3xl font-semibold">Sistema de Gestión de Tareas - API REST</h1>
            </header>

            <section class="bg-white shadow rounded-lg p-6 mb-6">
                <h2 class="text-xl font-medium mb-4">Endpoints Disponibles</h2>

                <div class="space-y-4">
                    <div class="border-l-4 border-blue-500 bg-gray-50 p-4 rounded">
                        <h3 class="font-semibold"><span class="text-blue-600">POST</span> <code class="text-green-600">/registro</code></h3>
                        <p class="text-sm">Registra un nuevo usuario</p>
                        <p class="text-sm font-mono mt-2">Body: {"usuario": "nombre", "contraseña": "1234"}</p>
                    </div>

                    <div class="border-l-4 border-blue-500 bg-gray-50 p-4 rounded">
                        <h3 class="font-semibold"><span class="text-blue-600">POST</span> <code class="text-green-600">/login</code></h3>
                        <p class="text-sm">Inicia sesión con credenciales</p>
                        <p class="text-sm font-mono mt-2">Body: {"usuario": "nombre", "contraseña": "1234"}</p>
                    </div>

                    <div class="border-l-4 border-yellow-500 bg-yellow-50 p-4 rounded">
                        <h3 class="font-semibold"><span class="text-yellow-600">POST</span> <code class="text-green-600">/signup</code> &amp; <code class="text-green-600">/signin</code></h3>
                        <p class="text-sm">Endpoints para recibir formularios o llamadas AJAX. No existen rutas GET de formulario en este servidor; use <code class="font-mono">/signup</code> y <code class="font-mono">/signin</code> con POST.</p>
                        <p class="text-xs text-gray-600 mt-2">Aceptan JSON o form-encoded. Campos reconocidos para usuario: <code class="font-mono">usuario</code>, <code class="font-mono">user</code>. Para contraseña: <code class="font-mono">contrasena</code>, <code class="font-mono">contraseña</code>, <code class="font-mono">password</code>, <code class="font-mono">pass</code>.</p>
                    </div>

                    <div class="border-l-4 border-blue-500 bg-gray-50 p-4 rounded">
                        <h3 class="font-semibold"><span class="text-blue-600">GET</span> <code class="text-green-600">/tareas</code></h3>
                        <p class="text-sm">Muestra página de bienvenida (HTML)</p>
                    </div>
                </div>
            </section>

            <section class="bg-white shadow rounded-lg p-6 mb-6">
                <h2 class="text-lg font-medium mb-3">Instrucciones de Uso</h2>
                <ol class="list-decimal list-inside space-y-1 text-sm">
                    <li>Registra un usuario usando <code class="font-mono">POST /registro</code></li>
                    <li>Inicia sesión usando <code class="font-mono">POST /login</code></li>
                    <li>Visita <code class="font-mono">GET /tareas</code> para ver la página de bienvenida</li>
                </ol>
            </section>

            <section class="bg-white shadow rounded-lg p-6 mb-6">
                <h2 class="text-lg font-medium mb-3">Rutas del Front</h2>
                <ul class="list-disc list-inside text-sm space-y-1">
                    <li><strong>POST /signup</strong> — alias pensado para recibir el formulario de registro; internamente llama a <code>/registro</code>.</li>
                    <li><strong>POST /signin</strong> — alias pensado para recibir el formulario de login; internamente llama a <code>/login</code>.</li>
                    <li><strong>GET/POST /signout</strong> — cierra sesión.</li>
                </ul>
            </section>

            <section class="bg-white shadow rounded-lg p-6">
                <h2 class="text-lg font-medium mb-3">Estado del Sistema</h2>
                <ul class="space-y-1 text-sm">
                    <li>Base de datos SQLite inicializada</li>
                    <li>Contraseñas hasheadas con algoritmo seguro (Werkzeug)</li>
                    <li>API REST funcional</li>
                </ul>
            </section>
        </main>
    </body>
    </html>
    '''
        return html

    @app.route('/registro', methods=['POST'])
    def registro():
        try:
            data = get_request_data()

            usuario = get_value_from_data(data, 'usuario', 'user')
            contraseña = get_value_from_data(data, 'contraseña', 'contrasena', 'password', 'pass')

            if not usuario or not contraseña:
                return jsonify({
                    'error': 'Datos incompletos',
                    'mensaje': 'Se requieren los campos: usuario, contraseña (o password)'
                }), 400

            if len(usuario) < 3:
                return jsonify({'error': 'El usuario debe tener al menos 3 caracteres'}), 400

            if len(contraseña) < 4:
                return jsonify({'error': 'La contraseña debe tener al menos 4 caracteres'}), 400

            contraseña_hash = hash_password(contraseña)

            conn = get_connection()
            cursor = conn.cursor()

            try:
                cursor.execute(
                    'INSERT INTO usuarios (usuario, contraseña) VALUES (?, ?)',
                    (usuario, contraseña_hash)
                )
                conn.commit()

                return jsonify({
                    'mensaje': 'Usuario registrado exitosamente',
                    'usuario': usuario,
                    'fecha_registro': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }), 201

            except Exception as e:
                # detectar conflicto de integridad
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
        return registro()

    @app.route('/login', methods=['POST'])
    def login():
        try:
            data = get_request_data()

            usuario = get_value_from_data(data, 'usuario', 'user')
            contraseña = get_value_from_data(data, 'contraseña', 'contrasena', 'password', 'pass')

            if not usuario or not contraseña:
                return jsonify({
                    'error': 'Datos incompletos',
                    'mensaje': 'Se requieren los campos: usuario, contraseña (o password)'
                }), 400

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
                return jsonify({
                    'mensaje': 'Inicio de sesión exitoso',
                    'usuario': user['usuario'],
                    'usuario_id': user['id'],
                    'fecha_login': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }), 200
            else:
                return jsonify({'error': 'Credenciales inválidas'}), 401

        except Exception as e:
            return jsonify({'error': 'Error interno del servidor', 'detalle': str(e)}), 500

    @app.route('/signin', methods=['POST'])
    def signin():
        return login()

    @app.route('/sigin', methods=['GET', 'POST'])
    def sigin_alias():
        if request.method == 'GET':
            return redirect(url_for('signin'))
        return signin()

    @app.route('/signout', methods=['GET', 'POST'])
    def signout():
        session = app.session_interface
        try:
            # usar flask session si está importado en contexto de app
            from flask import session as _session
            _session.pop('user_id', None)
            _session.pop('usuario', None)
        except Exception:
            pass

        if request.method == 'GET':
            return redirect(url_for('home'))
        return jsonify({'mensaje': 'Sesión cerrada'}), 200

    @app.route('/tareas', methods=['GET'])
    def tareas():
        html = '''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Bienvenida - Sistema de Tareas</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="min-h-screen bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center">
        <div class="bg-white rounded-xl shadow-xl max-w-2xl w-full p-8 mx-4">
            <h1 class="text-3xl font-bold text-gray-800 mb-4">Bienvenido al Sistema de Gestión de Tareas</h1>

            <p class="text-gray-600 mb-6">Tu API REST está funcionando correctamente. El sistema está listo para gestionar usuarios y tareas.</p>

            <div class="space-y-4">
                <div class="p-4 border rounded bg-gray-50">
                    <strong>Registro de Usuarios:</strong>
                    <div class="text-sm text-gray-600">Sistema de registro con contraseñas hasheadas</div>
                </div>

                <div class="p-4 border rounded bg-gray-50">
                    <strong>Autenticación:</strong>
                    <div class="text-sm text-gray-600">Inicio de sesión con verificación de credenciales</div>
                </div>

                <div class="p-4 border rounded bg-gray-50">
                    <strong>Base de Datos:</strong>
                    <div class="text-sm text-gray-600">Persistencia de datos con SQLite</div>
                </div>

                <div class="p-4 border rounded bg-gray-50">
                    <strong>API REST:</strong>
                    <div class="text-sm text-gray-600">Endpoints funcionales</div>
                </div>
            </div>

            <div class="mt-6 bg-green-50 border border-green-200 p-4 rounded">
                <div class="text-sm text-green-800">Estado del Sistema: Operativo</div>
                <div class="text-xs text-gray-500 mt-1">Fecha: ''' + datetime.now().strftime('%d/%m/%Y %H:%M:%S') + '''</div>
            </div>
        </div>
            <p style="margin-top: 30px; color: #888; font-size: 0.9em;">
                Desarrollado para el PFO2 - IFTS 29 Redes
            </p>
        </div>
    </body>
    </html>
    '''
        return html

    @app.route('/usuarios', methods=['GET'])
    def listar_usuarios():
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute('SELECT id, usuario, fecha_registro FROM usuarios')
            usuarios = cursor.fetchall()
            conn.close()

            usuarios_list = []
            for usuario in usuarios:
                usuarios_list.append({
                    'id': usuario[0],
                    'usuario': usuario[1],
                    'fecha_registro': usuario[2]
                })

            return jsonify({
                'usuarios': usuarios_list,
                'total': len(usuarios_list)
            }), 200

        except Exception as e:
            return jsonify({'error': 'Error al obtener usuarios', 'detalle': str(e)}), 500

    # Inicializar DB al registrar rutas (si no está ya inicializada)
    try:
        init_db()
    except Exception:
        pass
