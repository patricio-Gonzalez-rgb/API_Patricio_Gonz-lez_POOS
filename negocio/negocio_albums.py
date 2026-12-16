"""Operaciones GET, POST, PUT y DELETE del recurso albums."""

from auxiliares.urls import albums_url
from negocio.cliente_api import solicitar


def get_all():
    return solicitar('GET', albums_url)


def get_by_id(id_recurso):
    return solicitar('GET', f'{albums_url}/{id_recurso}')


def create(datos):
    return solicitar('POST', albums_url, datos)


def update(id_recurso, datos):
    return solicitar('PUT', f'{albums_url}/{id_recurso}', datos)


def delete(id_recurso):
    return solicitar('DELETE', f'{albums_url}/{id_recurso}')
