"""Operaciones GET, POST, PUT y DELETE del recurso posts."""

from auxiliares.urls import posts_url
from negocio.cliente_api import solicitar


def get_all():
    return solicitar('GET', posts_url)


def get_by_id(id_recurso):
    return solicitar('GET', f'{posts_url}/{id_recurso}')


def create(datos):
    return solicitar('POST', posts_url, datos)


def update(id_recurso, datos):
    return solicitar('PUT', f'{posts_url}/{id_recurso}', datos)


def delete(id_recurso):
    return solicitar('DELETE', f'{posts_url}/{id_recurso}')
