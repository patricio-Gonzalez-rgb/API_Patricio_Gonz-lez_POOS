"""Operaciones de photos para el usuario."""

from negocio import negocio_photos as negocio
from presentación.entradas import pedir_entero, pedir_texto, pedir_url
from presentación.tablas import mostrar_tabla, mostrar_respuesta

COLUMNAS = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']


def _fila(item):
    return [item.get('id', ''), item.get('albumId', ''), item.get('title', ''), item.get('url', ''), item.get('thumbnailUrl', '')]


def _pedir_datos():
    return {
        'albumId': pedir_entero('ID del álbum', 1, 100),
        'title': pedir_texto('Título'),
        'url': pedir_url('URL de la foto'),
        'thumbnailUrl': pedir_url('URL de la miniatura'),
    }


def _pedir_id():
    return pedir_entero('ID', 1, 5000)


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
