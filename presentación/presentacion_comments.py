"""Operaciones de comments para el usuario."""

from negocio import negocio_comments as negocio
from presentación.entradas import pedir_email, pedir_entero, pedir_texto
from presentación.tablas import mostrar_tabla, mostrar_respuesta

COLUMNAS = ['Id', 'Id Post', 'Nombre', 'Correo', 'Comentario']


def _fila(item):
    return [item.get('id', ''), item.get('postId', ''), item.get('name', ''), item.get('email', ''), item.get('body', '')]


def _pedir_datos():
    return {
        'postId': pedir_entero('ID de la publicación', 1, 100),
        'name': pedir_texto('Nombre', 100),
        'email': pedir_email('Correo'),
        'body': pedir_texto('Comentario', 500),
    }


def _pedir_id():
    return pedir_entero('ID', 1, 500)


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
