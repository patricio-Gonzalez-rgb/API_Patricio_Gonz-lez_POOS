"""Operaciones de todos para el usuario."""

from negocio import negocio_todos as negocio
from presentación.entradas import pedir_entero, pedir_si_no, pedir_texto
from presentación.tablas import mostrar_tabla, mostrar_respuesta

COLUMNAS = ['Id', 'Id Usuario', 'Título', 'Completada']


def _fila(item):
    return [item.get('id', ''), item.get('userId', ''), item.get('title', ''), item.get('completed', '')]


def _pedir_datos():
    return {
        'userId': pedir_entero('ID de usuario', 1, 10),
        'title': pedir_texto('Título'),
        'completed': pedir_si_no('¿Completada?'),
    }


def _pedir_id():
    return pedir_entero('ID', 1, 200)


def obtener_todos():
    respuesta = negocio.get_all()
    if respuesta:
        mostrar_tabla(COLUMNAS, [_fila(item) for item in respuesta])


def obtener_por_id():
    item = negocio.get_by_id(_pedir_id())
    if item:
        mostrar_tabla(COLUMNAS, [_fila(item)])


def crear():
    mostrar_respuesta('Creado con éxito:', negocio.create(_pedir_datos()))


def actualizar():
    id_recurso = _pedir_id()
    mostrar_respuesta('Actualizado con éxito:',
                      negocio.update(id_recurso, _pedir_datos()))


def eliminar():
    id_recurso = _pedir_id()
    if negocio.delete(id_recurso) is not None:
        print(f'Registro {id_recurso} eliminado con éxito.')
