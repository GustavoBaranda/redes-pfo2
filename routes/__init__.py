from flask import Flask
from db import init_db

def register_routes(app: Flask):
    # Importar internamente para evitar ciclos en la carga del paquete
    from . import home, auth_routes, forms, users

    home.register(app)
    auth_routes.register(app)
    forms.register(app)
    users.register(app)

    try:
        init_db()
    except Exception:
        pass
