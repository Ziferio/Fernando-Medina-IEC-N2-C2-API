"""Presentación e interacción con el usuario para el recurso users."""

from prettytable import PrettyTable

from auxiliares import pedir_entero, pedir_texto, pedir_email, pedir_si_no
from negocio import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
)


def obtener_users():
    """Muestra todos los usuarios en una tabla."""
    tabla = PrettyTable()
    tabla = get_users(tabla)

    if tabla.rows:
        print(tabla)


def obtener_user_por_id():
    """Solicita un ID y muestra los datos del usuario correspondiente."""
    user_id = pedir_entero('Ingrese el ID del usuario: ')
    user = get_user_by_id(user_id)

    if user:
        print(f'Datos del usuario {user_id}:')
        for clave, valor in user.items():
            print(f'  {clave}: {valor}')


def crear_user():
    """Solicita los datos y crea el usuario."""
    name = pedir_texto('Ingrese el nombre: ')
    username = pedir_texto('Ingrese el nombre de usuario: ')
    email = pedir_email('Ingrese el email: ')
    phone = pedir_texto('Ingrese el teléfono: ')
    website = pedir_texto('Ingrese el sitio web: ')
    post_users(name, username, email, phone, website)


def actualizar_user():
    """Solicita el ID y los datos nuevos, y actualiza el usuario."""
    user_id = pedir_entero('Ingrese el ID del usuario a actualizar: ')
    name = pedir_texto('Ingrese el nombre: ')
    username = pedir_texto('Ingrese el nombre de usuario: ')
    email = pedir_email('Ingrese el email: ')
    phone = pedir_texto('Ingrese el teléfono: ')
    website = pedir_texto('Ingrese el sitio web: ')
    update_user(user_id, name, username, email, phone, website)


def eliminar_user():
    """Solicita el ID y elimina el usuario."""
    user_id = pedir_entero('Ingrese el ID del usuario a eliminar: ')
    delete_user(user_id)
