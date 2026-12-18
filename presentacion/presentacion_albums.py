"""Presentación e interacción con el usuario para el recurso albums."""

from prettytable import PrettyTable

from auxiliares import pedir_entero, pedir_texto, pedir_email, pedir_si_no
from negocio import (
    get_albums,
    get_album_by_id,
    post_albums,
    update_album,
    delete_album
)


def obtener_albums():
    """Muestra todos los álbumes en una tabla."""
    tabla = PrettyTable()
    tabla = get_albums(tabla)

    if tabla.rows:
        print(tabla)


def obtener_album_por_id():
    """Solicita un ID y muestra los datos del álbum correspondiente."""
    album_id = pedir_entero('Ingrese el ID del álbum: ')
    album = get_album_by_id(album_id)

    if album:
        print(f'Datos del álbum {album_id}:')
        for clave, valor in album.items():
            print(f'  {clave}: {valor}')


def crear_album():
    """Solicita los datos y crea el álbum."""
    user_id = pedir_entero('Ingrese el ID del usuario: ')
    title = pedir_texto('Ingrese el título: ')
    post_albums(user_id, title)


def actualizar_album():
    """Solicita el ID y los datos nuevos, y actualiza el álbum."""
    album_id = pedir_entero('Ingrese el ID del álbum a actualizar: ')
    user_id = pedir_entero('Ingrese el ID del usuario: ')
    title = pedir_texto('Ingrese el título: ')
    update_album(album_id, user_id, title)


def eliminar_album():
    """Solicita el ID y elimina el álbum."""
    album_id = pedir_entero('Ingrese el ID del álbum a eliminar: ')
    delete_album(album_id)
