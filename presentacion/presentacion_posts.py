"""Presentación e interacción con el usuario para el recurso posts."""

from prettytable import PrettyTable

from auxiliares import pedir_entero, pedir_texto, pedir_email, pedir_si_no
from negocio import (
    get_posts,
    get_post_by_id,
    post_posts,
    update_post,
    delete_post
)


def obtener_posts():
    """Muestra todos las publicaciones en una tabla."""
    tabla = PrettyTable()
    tabla = get_posts(tabla)

    if tabla.rows:
        print(tabla)


def obtener_post_por_id():
    """Solicita un ID y muestra los datos de la publicación correspondiente."""
    post_id = pedir_entero('Ingrese el ID de la publicación: ')
    post = get_post_by_id(post_id)

    if post:
        print(f'Datos de la publicación {post_id}:')
        for clave, valor in post.items():
            print(f'  {clave}: {valor}')


def crear_post():
    """Solicita los datos y crea la publicación."""
    user_id = pedir_entero('Ingrese el ID del usuario: ')
    title = pedir_texto('Ingrese el título: ')
    body = pedir_texto('Ingrese el contenido: ')
    post_posts(user_id, title, body)


def actualizar_post():
    """Solicita el ID y los datos nuevos, y actualiza la publicación."""
    post_id = pedir_entero('Ingrese el ID de la publicación a actualizar: ')
    user_id = pedir_entero('Ingrese el ID del usuario: ')
    title = pedir_texto('Ingrese el título: ')
    body = pedir_texto('Ingrese el contenido: ')
    update_post(post_id, user_id, title, body)


def eliminar_post():
    """Solicita el ID y elimina la publicación."""
    post_id = pedir_entero('Ingrese el ID de la publicación a eliminar: ')
    delete_post(post_id)
