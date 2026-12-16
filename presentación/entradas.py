"""Solicita datos y repite la pregunta hasta que sean válidos."""

from auxiliares import validaciones as v


def _pedir(mensaje, validar, error):
    while True:
        valor = validar(input(mensaje))
        if valor is not None:
            return valor
        print(error)


def pedir_entero(mensaje, minimo, maximo):
    return _pedir(f'{mensaje} [{minimo}-{maximo}]: ',
                  lambda t: v.validar_entero(t, minimo, maximo),
                  f'Ingrese un número entre {minimo} y {maximo}.')


def pedir_texto(mensaje, maximo=200):
    return _pedir(f'{mensaje}: ', lambda t: v.validar_texto(t, maximo),
                  f'El texto es obligatorio y de máximo {maximo} caracteres.')


def pedir_email(mensaje):
    return _pedir(f'{mensaje}: ', v.validar_email, 'Correo no válido.')


def pedir_url(mensaje):
    return _pedir(f'{mensaje}: ', v.validar_url, 'URL no válida (http o https).')


def pedir_si_no(mensaje):
    opciones = {'s': True, 'n': False}
    return _pedir(f'{mensaje} [s/n]: ', lambda t: opciones.get(t.strip().lower()),
                  'Responda s o n.')
