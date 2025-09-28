import os
from flask import Flask
from routes import register_routes
from db import init_db

def create_app():
    app = Flask(__name__)
    app.config['JSON_AS_ASCII'] = False
    app.secret_key = os.environ.get('FLASK_SECRET') or os.urandom(24)

    register_routes(app)

    return app

app = create_app()

if __name__ == '__main__':
    init_db()

    print("Iniciando Sistema de Gestión de Tareas...")
    print("Base de datos inicializada")
    print(f"Servidor disponible en: http://localhost:{os.environ.get('PORT','5000')}")
    print("Endpoints disponibles:")
    print("   - POST /registro")
    print("   - POST /login")
    print("   - GET /tareas")
    print("   - GET /usuarios (para testing)")

    port = int(os.environ.get('PORT', '5000'))
    app.run(debug=True, host='0.0.0.0', port=port)