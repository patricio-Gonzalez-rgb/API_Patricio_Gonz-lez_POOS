"""Operaciones GET, POST, PUT y DELETE del recurso comments."""

from auxiliares.urls import comments_url
from negocio.cliente_api import solicitar


def get_all():
    return solicitar('GET', comments_url)


def get_by_id(id_recurso):
    return solicitar('GET', f'{comments_url}/{id_recurso}')


def create(datos):
    return solicitar('POST', comments_url, datos)


def update(id_recurso, datos):
    return solicitar('PUT', f'{comments_url}/{id_recurso}', datos)


def delete(id_recurso):
    return solicitar('DELETE', f'{comments_url}/{id_recurso}')
