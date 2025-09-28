import os
import re
import requests
import json

# Valida y normaliza la URL base del servidor para las pruebas
def _sanitize_base_url(url: str) -> str:
    """Normaliza y valida una URL base simple. Si la URL es inválida, devuelve
    el valor por defecto 'http://localhost:5000'."""
    default = "http://localhost:5000"
    if not isinstance(url, str):
        return default
    url = url.strip()
    # Acepta sólo URLs simples con http/https, sin rutas complejas
    if re.match(r"^https?://[^\s/]+(:\d+)?$", url):
        return url
    # Si no pasa la validación, informar y usar valor por defecto
    print(f"Valor de TEST_BASE_URL inválido: {url!r}. Usando {default}")
    return default


BASE_URL = _sanitize_base_url(os.environ.get("TEST_BASE_URL", "http://localhost:5000"))

def test_registro():
    """Prueba el endpoint de registro"""
    print("Probando registro de usuario...")
    
    url = f"{BASE_URL}/registro"
    data = {
        "usuario": "usuario_test",
        "contraseña": "1234567"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
        if response.status_code == 201:
            print("Registro exitoso")
            return True
        elif response.status_code == 409:
            print("Usuario ya existe")
            return True
        else:
            print("Error en registro")
            return False
            
    except requests.exceptions.ConnectionError:
        print("Error: No se puede conectar al servidor. ¿Está ejecutándose?")
        return False
    except Exception as e:
        print(f"Error inesperado: {e}")
        return False

def test_login():
    """Prueba el endpoint de login"""
    print("\nProbando login...")
    
    url = f"{BASE_URL}/login"
    data = {
        "usuario": "usuario_test",
        "contraseña": "1234567"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
        if response.status_code == 200:
            print("Login exitoso")
            return True
        else:
            print("Error en login")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_login_incorrecto():
    # Prueba el endpoint de login con credenciales incorrectas
    print("\nProbando login con credenciales incorrectas...")
    
    url = f"{BASE_URL}/login"
    data = {
        "usuario": "usuario_test",
        "contraseña": "contraseña_incorrecta"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
        if response.status_code == 401:
            print("Rechazo correcto de credenciales inválidas")
            return True
        else:
            print("Error: debería rechazar credenciales incorrectas")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_tareas_html():
    # Prueba el endpoint de tareas (HTML)
    print("\nProbando página de tareas...")
    
    url = f"{BASE_URL}/tareas"
    
    try:
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        print(f"Content Type: {response.headers.get('content-type')}")
        print(f"Content Length: {len(response.text)} caracteres")
        
        if response.status_code == 200 and 'text/html' in response.headers.get('content-type', ''):
            print("Página HTML cargada correctamente")
            return True
        else:
            print("Error al cargar página HTML")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_usuarios_list():
    # Prueba el endpoint de listar usuarios
    print("\nProbando listado de usuarios...")
    
    url = f"{BASE_URL}/usuarios"
    
    try:
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
        if response.status_code == 200:
            print("Listado de usuarios correcto")
            return True
        else:
            print("Error al listar usuarios")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    # Ejecuta todas las pruebas
    print("Iniciando pruebas del Sistema de Gestión de Tareas")
    print("=" * 60)
    
    # Verifica que el servidor esté corriendo
    try:
        response = requests.get(BASE_URL)
        if response.status_code != 200:
            print("El servidor no responde correctamente")
            return
    except Exception:
        print(f"Error: El servidor no está ejecutándose en {BASE_URL}")
        print("   Ejecuta: python servidor.py")
        return
    
    # Ejecutar pruebas
    tests = [
        test_registro,
        test_login,
        test_login_incorrecto,
        test_tareas_html,
        test_usuarios_list
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 60)
    print(f"Resultados: {passed}/{total} pruebas pasaron")
    
    if passed == total:
        print("Todas las pruebas pasaron exitosamente")
    else:
        print("Algunas pruebas fallaron. Revisa los logs arriba.")

if __name__ == "__main__":
    main()