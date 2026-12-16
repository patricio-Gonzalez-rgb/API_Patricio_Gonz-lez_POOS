"""Envío de solicitudes HTTP y lectura de respuestas JSON."""

import requests


def solicitar(metodo, url, datos=None):
    """Envía la solicitud y devuelve el JSON, o None si algo falla."""
    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=10)
    except requests.exceptions.Timeout:
        print('La API tardó demasiado en responder.')
        return None
    except requests.exceptions.ConnectionError:
        print('No hay conexión con la API. Revise su internet.')
        return None
    except requests.exceptions.RequestException as error:
        print(f'Error en la solicitud: {error}')
        return None

    if not 200 <= respuesta.status_code < 300:
        print(f'La API respondió con error HTTP {respuesta.status_code}.')
        return None
    if not respuesta.content:
        return {}
    try:
        return respuesta.json()
    except ValueError:
        print('La respuesta de la API no es un JSON válido.')
        return None
