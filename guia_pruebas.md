# Guía de Pruebas Manuales

## 1. Probar Registro de Usuario

```bash
curl -X POST http://localhost:5000/registro \
  -H "Content-Type: application/json" \
  -d '{"usuario": "juan_perez", "contraseña": "1234567"}'
```

**Respuesta esperada:**
```json
{
  "mensaje": "Usuario registrado exitosamente",
  "usuario": "juan_perez",
  "fecha_registro": "2025-09-28 13:15:30"
}
```

## 2. Probar Login Exitoso

```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"usuario": "juan_perez", "contraseña": "1234567"}'
```

**Respuesta esperada:**
```json
{
  "mensaje": "Inicio de sesión exitoso",
  "usuario": "juan_perez",
  "usuario_id": 1,
  "fecha_login": "2025-09-28 13:16:45"
}

_Ejemplo visual:_

![Respuesta Login](img/login.png)
```

## 3. Probar Login Fallido

```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"usuario": "juan_perez", "contraseña": "incorrecta"}'
```

**Respuesta esperada:**
```json
{
  "error": "Credenciales inválidas"
}
```

## 4. Ver Página de Tareas (HTML)

```bash
curl http://localhost:5000/tareas
```

**Resultado:** Página HTML de bienvenida

_Captura de la página de tareas:_

![Página de Tareas](img/tarea.png)

## 5. Listar Usuarios (Testing)

```bash
curl http://localhost:5000/usuarios
```

**Respuesta esperada:**
```json
{
  "usuarios": [
    {
      "id": 1,
      "usuario": "juan_perez",
      "fecha_registro": "2025-09-28 13:15:30"
    }
  ],
  "total": 1
}
```

## 6. Probar Error de Registro (Usuario Duplicado)

```bash
curl -X POST http://localhost:5000/registro \
  -H "Content-Type: application/json" \
  -d "{\"usuario\": \"juan_perez\", \"contraseña\": \"otra_contraseña\"}"
```

**Respuesta esperada:**
```json
{
  "error": "El usuario ya existe"
}
```

## URLs para Navegador

- Página Principal: http://localhost:5000
- Página de Tareas: http://localhost:5000/tareas

## 📱 Pruebas con Postman/Insomnia

### Configuración Base:
- **Base URL:** `http://localhost:5000`
- **Content-Type:** `application/json`

### Collection de Endpoints:

1. **POST /registro**
   ```json
   {
     "usuario": "gustavo_baranda",
     "contraseña": "Prueba123!"
   }
   ```

2. **POST /login**
   ```json
   {
     "usuario": "gustavo_baranda",
     "contraseña": "Prueba123!"
   }
   ```

3. **GET /tareas** (sin body)
4. **GET /usuarios** (sin body)

_Ejemplo de salida del script de pruebas (`python test_api.py`):_

![Salida de pruebas](img/test.png)