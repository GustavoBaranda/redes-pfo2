from flask import jsonify
from datetime import datetime

# Resumen simple (en el código):
# - POST /registro  : registra usuario (acepta JSON o form-encoded)
# - POST /login     : inicia sesión (acepta JSON o form-encoded)
# - POST /signup/sigin: alias (solo POST) que mapean a /registro y /login
# - GET /tareas     : página HTML de bienvenida
# - GET /usuarios   : lista de usuarios (solo para testing)
#
# El bloque HTML en la ruta '/' también incluye esta explicación breve

def register(app):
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
                <div class="mt-3 p-3 bg-blue-50 border border-blue-100 rounded text-sm text-gray-700">
                    <strong>Resumen rápido:</strong>
                    <div class="mt-1">Usa <code class="font-mono">POST /registro</code> para crear usuarios y <code class="font-mono">POST /login</code> para entrar. También existen alias <code class="font-mono">/signup</code> y <code class="font-mono">/signin</code> para llamadas desde formularios o AJAX. Los endpoints aceptan JSON o form-encoded.</div>
                </div>
            </header>
            <section class="bg-white shadow rounded-lg p-6 mb-6">
                <h2 class="text-xl font-medium mb-4">Endpoints Disponibles</h2>

                <div class="space-y-4">
                    <div class="border-l-4 border-blue-500 bg-gray-50 p-4 rounded">
                        <h3 class="font-semibold"><span class="text-blue-600">POST</span> <code class="text-green-600">/registro</code></h3>
                        <p class="text-sm">Registra un nuevo usuario</p>
                        <p class="text-sm font-mono mt-2">Body (JSON o form-encoded): {"usuario": "nombre", "contrasena": "1234"} — también se aceptan alias <code class="font-mono">user</code> y para contraseña <code class="font-mono">password</code>, <code class="font-mono">pass</code>, <code class="font-mono">contraseña</code>.</p>
                    </div>

                    <div class="border-l-4 border-blue-500 bg-gray-50 p-4 rounded">
                        <h3 class="font-semibold"><span class="text-blue-600">POST</span> <code class="text-green-600">/login</code></h3>
                        <p class="text-sm">Inicia sesión con credenciales</p>
                        <p class="text-sm font-mono mt-2">Body (JSON o form-encoded): {"usuario": "nombre", "contrasena": "1234"} — alias aceptados: <code class="font-mono">user</code>, <code class="font-mono">password</code>, <code class="font-mono">pass</code>, <code class="font-mono">contraseña</code>.</p>
                    </div>

                    <div class="border-l-4 border-yellow-500 bg-yellow-50 p-4 rounded">
                        <h3 class="font-semibold"><span class="text-yellow-600">POST</span> <code class="text-green-600">/signup</code> &amp; <code class="text-green-600">/signin</code></h3>
                        <p class="text-sm">Alias (solo POST) pensados para llamadas AJAX o envío de formularios (internamente llaman a <code>/registro</code> y <code>/login</code> respectivamente).</p>
                        <p class="text-xs text-gray-600 mt-2">Aceptan Content-Type: <code>application/json</code> o <code>application/x-www-form-urlencoded</code>. Campos reconocidos para usuario: <code class="font-mono">usuario</code>, <code class="font-mono">user</code>. Para contraseña: <code class="font-mono">contrasena</code>, <code class="font-mono">contraseña</code>, <code class="font-mono">password</code>, <code class="font-mono">pass</code>.</p>
                    </div>

                    <div class="border-l-4 border-blue-500 bg-gray-50 p-4 rounded">
                        <h3 class="font-semibold"><span class="text-blue-600">GET</span> <code class="text-green-600">/tareas</code></h3>
                        <p class="text-sm">Muestra página de bienvenida (HTML)</p>
                    </div>
                    <div class="border-l-4 border-blue-500 bg-gray-50 p-4 rounded">
                        <h3 class="font-semibold"><span class="text-blue-600">GET</span> <code class="text-green-600">/usuarios</code></h3>
                        <p class="text-sm">Lista los usuarios registrados (JSON) — útil para testing.</p>
                    </div>
                </div>
            </section>

            <section class="bg-white shadow rounded-lg p-6 mb-6">
                <h2 class="text-lg font-medium mb-3">Instrucciones de Uso</h2>
                <ol class="list-decimal list-inside space-y-1 text-sm">
                    <li>Registra un usuario usando <code class="font-mono">POST /registro</code> (JSON o form-encoded).</li>
                    <li>Inicia sesión usando <code class="font-mono">POST /login</code> (JSON o form-encoded).</li>
                    <li>Para llamadas AJAX use <code class="font-mono">POST /signup</code> y <code class="font-mono">POST /signin</code> con los alias de campo mencionados arriba.</li>
                    <li>Visita <code class="font-mono">GET /tareas</code> para ver la página de bienvenida</li>
                </ol>
            </section>

            <section class="bg-white shadow rounded-lg p-6 mb-6">
                <h2 class="text-lg font-medium mb-3">Rutas del Front</h2>
                <ul class="list-disc list-inside text-sm space-y-1">
                    <li><strong>POST /signup</strong> — alias (solo POST) para registro (mapea a <code>/registro</code>).</li>
                    <li><strong>POST /signin</strong> — alias (solo POST) para login (mapea a <code>/login</code>).</li>
                    <li><strong>GET/POST /signout</strong> — cierra sesión (según implementación puede aceptar GET y/o POST).</li>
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

    </body>
    </html>
    '''
        return html
