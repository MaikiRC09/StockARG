"""Funciones utilitarias de validación y seguridad."""

import re
import bcrypt
import random
import string

def email_valido(email):
    """Valida el formato básico de un email."""
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def password_valida(password):
    """Valida políticas mínimas de contraseña."""
    if len(password) < 8:
        return False
    if not any(c.isdigit() for c in password):
        return False
    if not any(c.isalpha() for c in password):
        return False
    return True

def generar_codigo():
    """Genera un código numérico de 6 dígitos."""
    return ''.join(random.choices(string.digits, k=6))

def hash_password(password):
    """Hashea un password con bcrypt."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verificar_password(password, password_hash):
    """Verifica un password contra un hash bcrypt."""
    return bcrypt.checkpw(password.encode(), password_hash.encode())
