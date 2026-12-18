"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import photos_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_photos(tabla:PrettyTable):
    """Carga las fotos en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(photos_url, timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id','Id Álbum','Título','URL','Miniatura']
        tabla.max_width = {
            'Id':10,
            'Id Álbum':10,
            'Título':30,
            'URL':40,
            'Miniatura':40
        }

        for photo in respuesta.json():
            tabla.add_row([photo['id'], photo['albumId'], photo['title'], photo['url'], photo['thumbnailUrl']])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió fotos.')
    else:
        print(f'No se pudieron obtener las fotos. Código de respuesta: {respuesta.status_code}')

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene y devuelve la foto por su ID."""
    try:
        respuesta = requests.get(f'{photos_url}/{photo_id}', timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la foto {photo_id}.')
    else:
        print(f'No se pudo obtener la foto {photo_id}. Código de respuesta: {respuesta.status_code}')

    return None


def post_photos(album_id, title, url, thumbnail_url):
    """Crea la foto con los datos indicados."""
    photo = {
        'albumId':album_id,
        'title':title,
        'url':url,
        'thumbnailUrl':thumbnail_url
    }
    try:
        respuesta = requests.post(photos_url, json=photo, timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Foto creada con éxito:')
        if respuesta.content:
            print(f'Info de la foto: {respuesta.json()}')
    else:
        print(f'No se pudo crear la foto. Código de respuesta: {respuesta.status_code}')


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de la foto existente."""
    photo = {
        'albumId':album_id,
        'title':title,
        'url':url,
        'thumbnailUrl':thumbnail_url
    }
    try:
        respuesta = requests.put(f'{photos_url}/{photo_id}', json=photo, timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Foto actualizada con éxito:')
        if respuesta.content:
            print(f'Info de la foto: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar la foto. Código de respuesta: {respuesta.status_code}')


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    try:
        respuesta = requests.delete(f'{photos_url}/{photo_id}', timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print(f'Foto {photo_id} eliminada con éxito.')
    else:
        print(f'No se pudo eliminar la foto. Código de respuesta: {respuesta.status_code}')
