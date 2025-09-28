# 📝 Respuestas Conceptuales - PFO2

Este documento resume decisiones técnicas del proyecto y explica, de forma breve, por qué se eligieron ciertas soluciones.

## 🔐 ¿Por qué hashear contraseñas?

Razones principales:

- Protección contra violaciones de datos: si la base de datos se filtra, las contraseñas no estarán en texto plano.
- Privacidad: ni los administradores ni desarrolladores pueden conocer contraseñas reales.
- Irreversibilidad: los hashes modernos son unidireccionales y no permiten recuperar la contraseña original.
- Verificación segura: permite comprobar credenciales sin exponer la contraseña almacenada.

Implementación en este proyecto:

- Se usa Werkzeug (generate_password_hash / check_password_hash), que implementa PBKDF2 con sal e iteraciones. Es una opción segura, simple y adecuada para aplicaciones educativas y de producción ligera.

_Ilustración rápida:_

![Esquema de Login](img/login.png)

## 🗃️ ¿Por qué SQLite?

Ventajas para este proyecto:

- Simplicidad: no requiere servidor adicional; la DB es un único archivo (`sistema_tareas.db`).

_Ejemplo visual de la vista principal (HTML):_

![Vista Principal](img/raiz.png)
- Portabilidad: fácil de mover y respaldar.
- Adecuado para prototipos y entornos educativos con baja concurrencia.

Limitaciones:

- No es ideal para entornos de alta concurrencia o arquitecturas distribuidas; para producción se recomendaría PostgreSQL, MySQL o servicios gestionados.

## 🧭 Buenas prácticas aplicadas aquí

- Hashear contraseñas en el servidor antes de almacenarlas.
- Verificar con `check_password_hash` y permitir una migración desde hashes legacy (SHA-256) si fuera necesario.
- Mantener separación de responsabilidades: `db.py` (conexión/creación), `helpers.py` (hashing/parseo), `auth.py` (lógica de autenticación), `routes_pkg/` (rutas).

## 🔁 Migración de hashes legacy

Si hay usuarios creados con un hash simple (legacy) la aplicación intenta verificar con SHA-256 como fallback y, si coincide, re-hashea la contraseña con Werkzeug y actualiza la DB (migración automática al login).

## Conclusión

Para este PFO las decisiones tomadas (Werkzeug para hashing y SQLite para persistencia) balancean seguridad, simplicidad y facilidad de despliegue en un contexto educativo.