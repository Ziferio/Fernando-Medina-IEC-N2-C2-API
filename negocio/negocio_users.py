"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_users(tabla:PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(users_url, timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id','Nombre','Usuario','Email','Teléfono','Sitio web']
        tabla.max_width = {
            'Id':10,
            'Nombre':25,
            'Usuario':20,
            'Email':30,
            'Teléfono':25,
            'Sitio web':20
        }

        for user in respuesta.json():
            tabla.add_row([user['id'], user['name'], user['username'], user['email'], user['phone'], user['website']])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print(f'No se pudieron obtener los usuarios. Código de respuesta: {respuesta.status_code}')

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve el usuario por su ID."""
    try:
        respuesta = requests.get(f'{users_url}/{user_id}', timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}. Código de respuesta: {respuesta.status_code}')

    return None


def post_users(name, username, email, phone, website):
    """Crea el usuario con los datos indicados."""
    user = {
        'name':name,
        'username':username,
        'email':email,
        'phone':phone,
        'website':website
    }
    try:
        respuesta = requests.post(users_url, json=user, timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print(f'No se pudo crear el usuario. Código de respuesta: {respuesta.status_code}')


def update_user(user_id, name, username, email, phone, website):
    """Actualiza los datos del usuario existente."""
    user = {
        'name':name,
        'username':username,
        'email':email,
        'phone':phone,
        'website':website
    }
    try:
        respuesta = requests.put(f'{users_url}/{user_id}', json=user, timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar el usuario. Código de respuesta: {respuesta.status_code}')


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    try:
        respuesta = requests.delete(f'{users_url}/{user_id}', timeout=10)
    except requests.exceptions.RequestException:
        print('Error de conexión: no se pudo comunicar con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar el usuario. Código de respuesta: {respuesta.status_code}')
