"""Punto de entrada de la aplicación JSONPlaceholder."""

from presentación import iniciar_sesion, menu_principal


def main():
    """Valida el acceso y, solo si es correcto, muestra el menú."""
    try:
        if iniciar_sesion():
            menu_principal()
    except (KeyboardInterrupt, EOFError):
        print('\nPrograma finalizado.')


if __name__ == '__main__':
    main()
