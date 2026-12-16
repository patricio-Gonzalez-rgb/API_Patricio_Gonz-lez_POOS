"""Operaciones GET, POST, PUT y DELETE del recurso users."""

from auxiliares.urls import users_url
from negocio.cliente_api import solicitar


def get_all():
    return solicitar('GET', users_url)


def get_by_id(id_recurso):
    return solicitar('GET', f'{users_url}/{id_recurso}')


def create(datos):
    return solicitar('POST', users_url, datos)


def update(id_recurso, datos):
    return solicitar('PUT', f'{users_url}/{id_recurso}', datos)


def delete(id_recurso):
    return solicitar('DELETE', f'{users_url}/{id_recurso}')
