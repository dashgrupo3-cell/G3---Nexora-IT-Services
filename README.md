# Nexora IT Services – Web App

Flask + MySQL web para la presentación y venta de servicios IT.

## Estructura del proyecto

```
nexora/
├── app.py                  ← Aplicación Flask principal
├── schema.sql              ← Script SQL para crear las tablas
├── requirements.txt        ← Dependencias Python
└── templates/
    ├── base.html           ← Layout base (nav, footer, flash messages)
    ├── index.html          ← Landing page
    ├── servicios.html      ← Catálogo completo de servicios
    ├── casos_exito.html    ← Casos de éxito detallados
    ├── cita.html           ← Formulario de solicitud de cita
    ├── contacto.html       ← Formulario de contacto / leads
    └── resenas.html        ← Reseñas de clientes + formulario
```

## Rutas disponibles

| Ruta            | Descripción                                      |
|-----------------|--------------------------------------------------|
| `/`             | Landing page con hero, servicios y testimonios   |
| `/servicios`    | Catálogo completo con planes por servicio        |
| `/casos-exito`  | Casos de éxito detallados con métricas           |
| `/cita`         | Formulario de solicitud de cita (→ BD `citas`)   |
| `/contacto`     | Formulario de contacto/leads (→ BD `contactos`)  |
| `/resenas`      | Listado + formulario de reseñas (→ BD `resenas`) |

## Instalación

### 1. Base de datos MySQL

```sql
-- Conectar como root y crear el usuario si no existe:
CREATE USER 'flask'@'localhost' IDENTIFIED BY 'P@ssw0rd!';
GRANT ALL PRIVILEGES ON flask.* TO 'flask'@'localhost';
FLUSH PRIVILEGES;

-- Ejecutar el schema:
mysql -u flask -p'P@ssw0rd!' < schema.sql
```

### 2. Entorno Python

```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
# venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

### 3. Ejecutar

```bash
python app.py
# → http://127.0.0.1:5000
```

## Tablas en base de datos

### `citas`
Solicitudes de cita para presentación de servicios.
Campos: `nombre`, `empresa`, `email`, `telefono`, `servicio`, `fecha`, `hora`, `mensaje`, `estado`, `created_at`

### `contactos`
Leads y consultas del formulario de contacto.
Campos: `nombre`, `empresa`, `email`, `telefono`, `asunto`, `mensaje`, `leido`, `created_at`

### `resenas`
Testimonios de clientes. Campo `aprobada = 0` por defecto (requiere revisión manual).
Campos: `nombre`, `empresa`, `cargo`, `valoracion` (1-5), `comentario`, `aprobada`, `created_at`

## Aprobar reseñas manualmente

```sql
-- Ver reseñas pendientes:
SELECT id, nombre, empresa, valoracion, LEFT(comentario,80) FROM resenas WHERE aprobada = 0;

-- Aprobar una reseña:
UPDATE resenas SET aprobada = 1 WHERE id = <ID>;
```

## Producción

Para producción, usa **Gunicorn + Nginx**:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

Y cambia `app.secret_key` por una clave segura generada con:
```python
python -c "import secrets; print(secrets.token_hex(32))"
```
