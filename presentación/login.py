"""Pantalla de creación del primer usuario e inicio de sesión."""

from getpass import getpass

from auxiliares.validaciones import validar_usuario, validar_clave
from negocio import autenticacion

MAX_INTENTOS = 3


def _crear_primer_usuario():
    print('\n=== Crear usuario administrador ===')
    while True:
        usuario = validar_usuario(input('Usuario (4-20, letras, números o _): '))
        if usuario:
            break
        print('Usuario no válido.')
    while True:
        clave = validar_clave(getpass('Clave (mín. 8, con letras y números): '))
        if not clave:
            print('Clave no válida.')
        elif clave != getpass('Repita la clave: '):
            print('Las claves no coinciden.')
        else:
            break
    autenticacion.registrar_usuario(usuario, clave)
    print('Usuario creado. Ahora inicie sesión.')


def iniciar_sesion():
    """Devuelve True solo si las credenciales son correctas."""
    try:
        if not autenticacion.cargar_usuarios():
            _crear_primer_usuario()

        print('\n=== Inicio de sesión ===')
        for intento in range(1, MAX_INTENTOS + 1):
            usuario = validar_usuario(input('Usuario: '))
            clave = getpass('Clave (no se ve al escribir): ')
            if usuario and validar_clave(clave) and autenticacion.validar_acceso(usuario, clave):
                print(f'Bienvenido, {usuario}.')
                return True
            print(f'Credenciales incorrectas ({intento}/{MAX_INTENTOS}).')
    except (OSError, ValueError):
        print('No se pudo leer o guardar el archivo de usuarios.')

    print('Acceso denegado.')
    return False
