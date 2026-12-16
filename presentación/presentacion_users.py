"""Operaciones de users para el usuario."""

from negocio import negocio_users as negocio
from presentación.entradas import pedir_email, pedir_entero, pedir_texto
from presentación.tablas import mostrar_tabla, mostrar_respuesta

COLUMNAS = ['Id', 'Nombre', 'Usuario', 'Correo', 'Ciudad', 'Teléfono', 'Sitio web', 'Empresa']


def _fila(item):
    return [item.get('id', ''), item.get('name', ''), item.get('username', ''),
            item.get('email', ''), item.get('address', {}).get('city', ''),
            item.get('phone', ''), item.get('website', ''),
            item.get('company', {}).get('name', '')]


def _pedir_datos():
    return {
        'name': pedir_texto('Nombre', 100),
        'username': pedir_texto('Nombre de usuario', 30),
        'email': pedir_email('Correo'),
        'address': {
            'street': pedir_texto('Calle', 100),
            'city': pedir_texto('Ciudad', 50),
            'zipcode': pedir_texto('Código postal', 15),
        },
        'phone': pedir_texto('Teléfono', 30),
        'website': pedir_texto('Sitio web', 100),
        'company': {'name': pedir_texto('Empresa', 100)},
    }


def _pedir_id():
    return pedir_entero('ID', 1, 10)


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
