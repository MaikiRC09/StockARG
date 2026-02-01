# StockARG

Aplicación de escritorio para gestionar clientes, proveedores, productos y ventas con un login moderno y tema oscuro.

## Funcionalidades
- Login con email/contraseña y Google.
- Registro con verificación por email.
- ABM de Clientes, Proveedores, Productos y Ventas.
- Menú principal con accesos rápidos.
- Sesión persistente.
- UI dark consistente en todas las ventanas.

## Tecnologías
- Python 3.12+ (recomendado)
- Tkinter
- MySQL
- SendGrid (envío de emails)
- Google OAuth

## Instalación
1) Crear entorno virtual:
```bash
python -m venv .venv
```
2) Activar entorno:
```bash
# Windows
.venv\Scripts\activate
```
3) Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Configuración
Copiá `.env.example` a `.env` y completá:
```
SENDGRID_API_KEY=TU_API_KEY
DB_USER=TU_USUARIO
DB_PASSWORD=TU_PASSWORD
DB_HOST=TU_HOST
DB_NAME=TU_BASE
DB_PORT=3306
```

Si usás `email.env`, también se carga automáticamente.

## Uso
```bash
python Main.py
```

## Capturas
Colocá tus imágenes en `screenshots/` y actualizá los enlaces:

![Login](screenshots/login.png)
![Menu](screenshots/menu.png)
![Clientes](screenshots/clientes.png)
![Ventas](screenshots/ventas.png)

## Consideraciones de desarrollo
- Validación de campos obligatorios en todas las acciones CRUD.
- Estética unificada con tema oscuro.
- Conexión a base mediante variables de entorno.
- Diálogos personalizados para errores y confirmaciones.

## Build ejecutable (Windows)
Instalar PyInstaller:
```bash
pip install pyinstaller
```

Generar ejecutable:
```bash
pyinstaller --noconsole --onefile --name StockARG Main.py --add-data "Assets;Assets" --add-data "client_secret.json;." --add-data "email.env;."
```

El ejecutable quedará en `dist/StockARG.exe`.

## Descargar como ZIP
En GitHub: Code → Download ZIP.
