"""Operaciones GET, POST, PUT y DELETE del recurso todos."""

from auxiliares.urls import todos_url
from negocio.cliente_api import solicitar


def get_all():
    return solicitar('GET', todos_url)


def get_by_id(id_recurso):
    return solicitar('GET', f'{todos_url}/{id_recurso}')


def create(datos):
    return solicitar('POST', todos_url, datos)


def update(id_recurso, datos):
    return solicitar('PUT', f'{todos_url}/{id_recurso}', datos)


def delete(id_recurso):
    return solicitar('DELETE', f'{todos_url}/{id_recurso}')
