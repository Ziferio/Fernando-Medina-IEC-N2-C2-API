"""Presentación e interacción con el usuario para el recurso photos."""

from prettytable import PrettyTable

from auxiliares import pedir_entero, pedir_texto, pedir_email, pedir_si_no
from negocio import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo
)


def obtener_photos():
    """Muestra todos las fotos en una tabla."""
    tabla = PrettyTable()
    tabla = get_photos(tabla)

    if tabla.rows:
        print(tabla)


def obtener_photo_por_id():
    """Solicita un ID y muestra los datos de la foto correspondiente."""
    photo_id = pedir_entero('Ingrese el ID de la foto: ')
    photo = get_photo_by_id(photo_id)

    if photo:
        print(f'Datos de la foto {photo_id}:')
        for clave, valor in photo.items():
            print(f'  {clave}: {valor}')


def crear_photo():
    """Solicita los datos y crea la foto."""
    album_id = pedir_entero('Ingrese el ID del álbum: ')
    title = pedir_texto('Ingrese el título: ')
    url = pedir_texto('Ingrese la URL de la foto: ')
    thumbnail_url = pedir_texto('Ingrese la URL de la miniatura: ')
    post_photos(album_id, title, url, thumbnail_url)


def actualizar_photo():
    """Solicita el ID y los datos nuevos, y actualiza la foto."""
    photo_id = pedir_entero('Ingrese el ID de la foto a actualizar: ')
    album_id = pedir_entero('Ingrese el ID del álbum: ')
    title = pedir_texto('Ingrese el título: ')
    url = pedir_texto('Ingrese la URL de la foto: ')
    thumbnail_url = pedir_texto('Ingrese la URL de la miniatura: ')
    update_photo(photo_id, album_id, title, url, thumbnail_url)


def eliminar_photo():
    """Solicita el ID y elimina la foto."""
    photo_id = pedir_entero('Ingrese el ID de la foto a eliminar: ')
    delete_photo(photo_id)
