"""Muestra objetos JSON en tablas."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.validaciones import sanear_texto


def mostrar_tabla(columnas, filas):
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = columnas
    tabla.max_width = 30
    for fila in filas:
        tabla.add_row([sanear_texto(dato) for dato in fila])
    print(tabla)


def mostrar_respuesta(mensaje, respuesta):
    """Informa el resultado de un POST o PUT."""
    if respuesta is not None:
        print(mensaje)
        print(respuesta)
