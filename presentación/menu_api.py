"""Menú principal y submenú CRUD de cada recurso."""

from auxiliares.menus import grupos
from presentación import (presentacion_posts, presentacion_comments,
                          presentacion_albums, presentacion_photos,
                          presentacion_todos, presentacion_users)

MODULOS = {
    'posts': presentacion_posts,
    'comments': presentacion_comments,
    'albums': presentacion_albums,
    'photos': presentacion_photos,
    'todos': presentacion_todos,
    'users': presentacion_users,
}


def menu_recurso(nombre):
    modulo = MODULOS[nombre]
    acciones = {
        '1': ('GET (todos)', modulo.obtener_todos),
        '2': ('GET por ID', modulo.obtener_por_id),
        '3': ('POST', modulo.crear),
        '4': ('PUT', modulo.actualizar),
        '5': ('DELETE', modulo.eliminar),
    }
    while True:
        print(f'\n=== Operaciones de {nombre} ===')
        for opcion, (texto, _) in acciones.items():
            print(f'{opcion}. {texto}')
        print('6. Volver al menú principal')

        seleccion = input('Seleccione una operación [1-6]: ').strip()
        if seleccion == '6':
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print('Opción no válida.')


def menu_principal():
    while True:
        print('\n=== Menú principal ===')
        for opcion, grupo in grupos.items():
            print(f'{opcion}. {grupo}')
        print('0. Salir')

        seleccion = input('Seleccione una opción [0-6]: ').strip()
        if seleccion == '0':
            return
        if seleccion in grupos:
            menu_recurso(grupos[seleccion])
        else:
            print('Opción no válida.')
