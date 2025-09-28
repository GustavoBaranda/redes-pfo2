# Sistema de Gestión de Tareas - PFO2

Proyecto: sistema de gestión de tareas con API REST desarrollado en Flask, con autenticación y persistencia en SQLite.

## Características

- Registro de usuarios con contraseñas hasheadas (usando una función de hash segura)
- Autenticación con verificación de credenciales
- Base de datos SQLite para persistencia de datos
- API REST con endpoints funcionales
- Interfaz web de bienvenida

## 🛠️ Instalación y Configuración

### Requisitos Previos
- Python 3.7+
- pip (gestor de paquetes de Python)

### 1. Clonar el repositorio
```bash
git clone <URL_DEL_REPOSITORIO>
cd sistema-gestion-tareas
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Ejecutar el servidor
```bash
python servidor.py
```

El servidor estará disponible en: `http://localhost:5000` (puerto por defecto; puede cambiarse con la variable de entorno `PORT`)

### Ejecutar la suite de pruebas incluida
El repositorio incluye un script de pruebas `test_api.py` que realiza una serie de comprobaciones funcionales.

Por defecto en este proyecto recomendamos ejecutar la suite de pruebas apuntando al puerto `5001` (para evitar conflictos con instancias que usen el puerto 5000). Para ejecutar las pruebas contra `http://localhost:5001` exporta la variable de entorno `TEST_BASE_URL` y, si corresponde, arranca el servidor en el mismo puerto:

```bash
# En Git Bash / bash.exe (arrancar servidor en 5001 y ejecutar tests)
export PORT=5001
python servidor.py &
export TEST_BASE_URL=http://localhost:5001
python test_api.py

# PowerShell (arrancar servidor en 5001 y ejecutar tests)
$env:PORT = "5001"
Start-Process -NoNewWindow python -ArgumentList 'servidor.py'
$env:TEST_BASE_URL = "http://localhost:5001"
python test_api.py
```

 
## Endpoints de la API

### Registro de Usuario
**POST** `/registro`

**Body (JSON):**
```json
{
    "usuario": "nombre_usuario",
    "contraseña": "mi_contraseña"
}
```

**Respuesta exitosa (201):**
```json
{
    "mensaje": "Usuario registrado exitosamente",
    "usuario": "nombre_usuario",
    "fecha_registro": "2025-09-28 10:30:45"
}
```

### Inicio de Sesión
**POST** `/login`

**Body (JSON):**
```json
{
    "usuario": "nombre_usuario",
    "contraseña": "mi_contraseña"
}
```

**Respuesta exitosa (200):**
```json
{
    "mensaje": "Inicio de sesión exitoso",
    "usuario": "nombre_usuario",
    "usuario_id": 1,
    "fecha_login": "2025-09-28 10:35:20"
}
```

### Página de Bienvenida
**GET** `/tareas`

Muestra una página HTML de bienvenida con información del sistema.

### Listar Usuarios (Testing)
**GET** `/usuarios`

Endpoint adicional para ver usuarios registrados (solo para pruebas).

## Pruebas con cURL

### Registrar un usuario:
```bash
curl -X POST http://localhost:5000/registro \
  -H "Content-Type: application/json" \
  -d '{"usuario": "testuser", "contraseña": "1234"}'
```

### Iniciar sesión:
```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"usuario": "testuser", "contraseña": "1234"}'
```

### Ver página de tareas:
```bash
curl http://localhost:5000/tareas
```

## Pruebas con Postman/Insomnia

### 1. Registro de Usuario
- **Método:** POST
- **URL:** `http://localhost:5000/registro`
- **Headers:** `Content-Type: application/json`
- **Body:**
```json
{
    "usuario": "juan_perez",
    "contraseña": "micontraseña123"
}
```

### 2. Login
- **Método:** POST
- **URL:** `http://localhost:5000/login`
- **Headers:** `Content-Type: application/json`
- **Body:**
```json
{
    "usuario": "juan_perez",
    "contraseña": "micontraseña123"
}
```

### 3. Ver Tareas (Página HTML)
- **Método:** GET
- **URL:** `http://localhost:5000/tareas`

## Estructura de la Base de Datos

### Tabla `usuarios`
```sql
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT UNIQUE NOT NULL,
    contraseña TEXT NOT NULL,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Tabla `tareas`
```sql
CREATE TABLE tareas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER,
    titulo TEXT NOT NULL,
    descripcion TEXT,
    completada BOOLEAN DEFAULT FALSE,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
);
```

## Seguridad

### ¿Por qué hashear contraseñas?
- **Protección de datos:** Incluso si la base de datos es comprometida, las contraseñas no están en texto plano
- **Cumplimiento normativo:** Es una práctica estándar en desarrollo de aplicaciones
- **Irreversibilidad:** Las funciones hash son unidireccionales, imposibles de revertir
- **Integridad:** Permite verificar la autenticidad sin almacenar la contraseña real

### Ventajas de usar SQLite en este proyecto
- **Simplicidad:** No requiere instalación ni configuración de servidor de base de datos
- **Portabilidad:** Un solo archivo contiene toda la base de datos
- **Rendimiento:** Excelente para aplicaciones pequeñas y medianas
- **Fiabilidad:** Motor de base de datos robusto y ampliamente utilizado
- **Desarrollo rápido:** Ideal para prototipos y aplicaciones de desarrollo

## Estructura del Proyecto
```
sistema-gestion-tareas/
├── servidor.py          # API Flask principal (entrypoint)
├── db.py                # Conexión e inicialización de la base de datos
├── helpers.py           # Utilidades: parsing de requests, hashing, verificación
├── auth.py              # Lógica de autenticación y sesión
├── routes/              # Paquete con rutas modularizadas
│   ├── __init__.py
│   ├── home.py
│   ├── auth_routes.py
│   ├── forms.py
│   └── users.py
├── requirements.txt     # Dependencias del proyecto
├── test_api.py          # Script de pruebas funcionales
├── README.md            # Documentación
└── sistema_tareas.db    # Base de datos SQLite (se crea automáticamente)
```

## Capturas de Pantalla

### Página Principal
![Página Principal](img/raiz.png)

### Página de Tareas
![Página de Tareas](img/tarea.png)

### Respuesta de Registro
![Registro Exitoso](img/registro.png)

### Respuesta de Login
![Login Exitoso](img/login.png)

### Resultados de la Suite de Pruebas
Salida de ejemplo al ejecutar `python test_api.py` mostrando todas las pruebas exitosas:

![Resultados de Pruebas](img/test.png)

## Despliegue en GitHub Pages

Para alojar el proyecto en GitHub Pages:

1. Crear un repositorio en GitHub
2. Subir todos los archivos del proyecto
3. En Settings > Pages, seleccionar la rama main
4. El proyecto estará disponible en: `https://tu-usuario.github.io/sistema-gestion-tareas`

## Desarrollo

### Ejecutar en modo desarrollo:
```bash
python servidor.py
```

### Variables de entorno disponibles:
- `FLASK_DEBUG=1` - Modo debug
- `PORT=5000` - Puerto del servidor

## Notas Técnicas

- La base de datos se crea automáticamente al iniciar el servidor
- Las contraseñas se hashean usando Werkzeug (PBKDF2) para mejorar la seguridad
- El servidor está configurado para escuchar en todas las interfaces (0.0.0.0)
- Modo debug activado para desarrollo

## 👨‍💻 Autor

Desarrollado para el PFO2 - IFTS 29 Redes

## 📄 Licencia

Este proyecto es de uso educativo para el curso IFTS 29 Redes.