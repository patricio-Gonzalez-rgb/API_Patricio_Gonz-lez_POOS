"""Registro y validación de usuarios con claves protegidas por bcrypt."""

import json
from pathlib import Path

import bcrypt

ARCHIVO = Path(__file__).resolve().parent.parent / 'usuarios.json'


def cargar_usuarios():
    """Lee los usuarios guardados. Un archivo dañado detiene el acceso."""
    if not ARCHIVO.exists():
        return {}
    usuarios = json.loads(ARCHIVO.read_text(encoding='utf-8'))
    if not isinstance(usuarios, dict):
        raise ValueError('Formato de usuarios no válido.')
    return usuarios


def registrar_usuario(usuario, clave):
    """Guarda el usuario con el hash de la clave, nunca la clave en texto."""
    usuarios = cargar_usuarios()
    hash_clave = bcrypt.hashpw(clave.encode('utf-8'), bcrypt.gensalt())
    usuarios[usuario] = hash_clave.decode('utf-8')
    ARCHIVO.write_text(json.dumps(usuarios, indent=4), encoding='utf-8')


def validar_acceso(usuario, clave):
    """Compara la clave ingresada con el hash guardado."""
    hash_guardado = cargar_usuarios().get(usuario)
    if hash_guardado is None:
        return False
    try:
        return bcrypt.checkpw(clave.encode('utf-8'), hash_guardado.encode('utf-8'))
    except ValueError:
        return False
