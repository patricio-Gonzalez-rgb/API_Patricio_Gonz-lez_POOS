"""Validación y saneamiento de entradas. Devuelven None si el dato no es válido."""

import re
import unicodedata


def sanear_texto(texto):
    """Quita caracteres de control, etiquetas HTML y espacios sobrantes."""
    texto = ''.join(
        ' ' if c.isspace() else c
        for c in str(texto)
        if c.isspace() or not unicodedata.category(c).startswith('C')
    )
    texto = re.sub(r'<[^>]*>', '', texto)
    return ' '.join(texto.split())


def validar_texto(texto, maximo=200):
    texto = sanear_texto(texto)
    return texto if 1 <= len(texto) <= maximo else None


def validar_entero(texto, minimo, maximo):
    texto = str(texto).strip()
    if not re.fullmatch(r'[0-9]{1,6}', texto):
        return None
    numero = int(texto)
    return numero if minimo <= numero <= maximo else None


def validar_email(texto):
    texto = str(texto).strip().lower()
    patron = r'[a-z0-9._%+-]+@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}'
    return texto if len(texto) <= 100 and re.fullmatch(patron, texto) else None


def validar_url(texto):
    texto = str(texto).strip()
    patron = r'https?://[A-Za-z0-9.-]+\.[A-Za-z]{2,}(/[A-Za-z0-9._~/%?=&#-]*)?'
    return texto if len(texto) <= 200 and re.fullmatch(patron, texto) else None


def validar_usuario(texto):
    """Usuario: 4 a 20 letras, números o guion bajo."""
    texto = str(texto).strip().lower()
    return texto if re.fullmatch(r'[a-z0-9_]{4,20}', texto) else None


def validar_clave(clave):
    """Clave: 8 caracteres o más (máx. 72 bytes), con letras y números."""
    if len(clave) < 8 or len(clave.encode('utf-8')) > 72:
        return None
    if not re.search(r'[A-Za-z]', clave) or not re.search(r'[0-9]', clave):
        return None
    return clave
