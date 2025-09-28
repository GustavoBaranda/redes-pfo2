from flask import jsonify
from db import get_connection

def register(app):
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

            return jsonify({'usuarios': usuarios_list,'total': len(usuarios_list)}), 200
        except Exception as e:
            return jsonify({'error': 'Error al obtener usuarios', 'detalle': str(e)}), 500
