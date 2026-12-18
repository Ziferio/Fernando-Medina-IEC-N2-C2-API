"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import comments_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_comments(tabla:PrettyTable):
    """Carga los comentarios en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(comments_url, timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id','Id Post','Nombre','Email','Contenido']
        tabla.max_width = {
            'Id':10,
            'Id Post':10,
            'Nombre':30,
            'Email':30,
            'Contenido':80
        }

        for comment in respuesta.json():
            tabla.add_row([comment['id'], comment['postId'], comment['name'], comment['email'], comment['body']])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió comentarios.')
    else:
        print(f'No se pudieron obtener los comentarios. Código de respuesta: {respuesta.status_code}')

    return tabla


def get_comment_by_id(comment_id):
    """Obtiene y devuelve el comentario por su ID."""
    try:
        respuesta = requests.get(f'{comments_url}/{comment_id}', timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el comentario {comment_id}.')
    else:
        print(f'No se pudo obtener el comentario {comment_id}. Código de respuesta: {respuesta.status_code}')

    return None


def post_comments(post_id, name, email, body):
    """Crea el comentario con los datos indicados."""
    comment = {
        'postId':post_id,
        'name':name,
        'email':email,
        'body':body
    }
    try:
        respuesta = requests.post(comments_url, json=comment, timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Comentario creado con éxito:')
        if respuesta.content:
            print(f'Info del comentario: {respuesta.json()}')
    else:
        print(f'No se pudo crear el comentario. Código de respuesta: {respuesta.status_code}')


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza los datos del comentario existente."""
    comment = {
        'postId':post_id,
        'name':name,
        'email':email,
        'body':body
    }
    try:
        respuesta = requests.put(f'{comments_url}/{comment_id}', json=comment, timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Comentario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del comentario: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar el comentario. Código de respuesta: {respuesta.status_code}')


def delete_comment(comment_id):
    """Elimina el comentario indicado por su ID."""
    try:
        respuesta = requests.delete(f'{comments_url}/{comment_id}', timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print(f'Comentario {comment_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar el comentario. Código de respuesta: {respuesta.status_code}')
