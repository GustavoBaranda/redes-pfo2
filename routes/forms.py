def register(app):
    @app.route('/signup', methods=['GET'])
    def registro_form():
        html = '''
        <!doctype html>
        <html lang="es">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Formulario Registro</title>
            <script src="https://cdn.tailwindcss.com"></script>
        </head>
        <body class="min-h-screen flex items-center justify-center bg-gray-50">
            <div class="w-full max-w-md bg-white rounded-lg shadow p-6">
                <h1 class="text-xl font-semibold mb-4">Registro de usuario</h1>
                <form id="registroForm" method="post" action="/signup" class="space-y-4" autocomplete="on">
                    <div>
                        <label for="r-usuario" class="block text-sm font-medium">Usuario</label>
                        <input id="r-usuario" name="usuario" required placeholder="ej: juan" autocomplete="username" class="mt-1 block w-full rounded border-gray-300 shadow-sm" />
                    </div>
                    <div>
                        <label for="r-pass" class="block text-sm font-medium">Contraseña</label>
                        <input id="r-pass" name="contrasena" type="password" required placeholder="Mínimo 4 caracteres" autocomplete="new-password" class="mt-1 block w-full rounded border-gray-300 shadow-sm" />
                    </div>

                    <!-- Hidden inputs con alias que el backend acepta -->
                    <input type="hidden" name="user" id="r-user-alias" />
                    <input type="hidden" name="contraseña" id="r-pass-accent" />
                    <input type="hidden" name="password" id="r-pass-password" />
                    <input type="hidden" name="pass" id="r-pass-pass" />

                    <div>
                        <button type="submit" class="w-full bg-blue-600 text-white py-2 rounded">Registrar</button>
                    </div>
                </form>
                <script>
                // Copia los valores a los alias antes de enviar el formulario
                (function(){
                    const form = document.getElementById('registroForm');
                    form.addEventListener('submit', function(){
                        const u = document.getElementById('r-usuario').value || '';
                        const p = document.getElementById('r-pass').value || '';
                        document.getElementById('r-user-alias').value = u;
                        document.getElementById('r-pass-accent').value = p;
                        document.getElementById('r-pass-password').value = p;
                        document.getElementById('r-pass-pass').value = p;
                    }, {passive: true});
                })();
                </script>
                <p class="text-xs text-gray-500 mt-3">Nota: este formulario envía form-encoded y el servidor lo acepta para pruebas.</p>
            </div>
        </body>
        </html>
        '''
        return html

    @app.route('/signin', methods=['GET'])
    def login_form():
        html = '''
        <!doctype html>
        <html lang="es">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Formulario Login</title>
            <script src="https://cdn.tailwindcss.com"></script>
        </head>
        <body class="min-h-screen flex items-center justify-center bg-gray-50">
            <div class="w-full max-w-md bg-white rounded-lg shadow p-6">
                <h1 class="text-xl font-semibold mb-4">Login</h1>
                <form id="loginForm" method="post" action="/signin" class="space-y-4" autocomplete="on">
                    <div>
                        <label for="l-usuario" class="block text-sm font-medium">Usuario</label>
                        <input id="l-usuario" name="usuario" required placeholder="tu usuario" autocomplete="username" class="mt-1 block w-full rounded border-gray-300 shadow-sm" />
                    </div>
                    <div>
                        <label for="l-pass" class="block text-sm font-medium">Contraseña</label>
                        <input id="l-pass" name="contrasena" type="password" required placeholder="tu contraseña" autocomplete="current-password" class="mt-1 block w-full rounded border-gray-300 shadow-sm" />
                    </div>

                    <!-- Hidden alias inputs -->
                    <input type="hidden" name="user" id="l-user-alias" />
                    <input type="hidden" name="contraseña" id="l-pass-accent" />
                    <input type="hidden" name="password" id="l-pass-password" />
                    <input type="hidden" name="pass" id="l-pass-pass" />

                    <div>
                        <button type="submit" class="w-full bg-green-600 text-white py-2 rounded">Entrar</button>
                    </div>
                </form>
                <script>
                (function(){
                    const f = document.getElementById('loginForm');
                    f.addEventListener('submit', function(){
                        const u = document.getElementById('l-usuario').value || '';
                        const p = document.getElementById('l-pass').value || '';
                        document.getElementById('l-user-alias').value = u;
                        document.getElementById('l-pass-accent').value = p;
                        document.getElementById('l-pass-password').value = p;
                        document.getElementById('l-pass-pass').value = p;
                    }, {passive: true});
                })();
                </script>
                <p class="text-xs text-gray-500 mt-3">Nota: usa el mismo usuario/contraseña registrado por la API.</p>
            </div>
        </body>
        </html>
        '''
        return html
