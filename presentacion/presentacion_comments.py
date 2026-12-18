"""Presentación e interacción con el usuario para el recurso comments."""

from prettytable import PrettyTable

from auxiliares import pedir_entero, pedir_texto, pedir_email, pedir_si_no
from negocio import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment
)


def obtener_comments():
    """Muestra todos los comentarios en una tabla."""
    tabla = PrettyTable()
    tabla = get_comments(tabla)

    if tabla.rows:
        print(tabla)


def obtener_comment_por_id():
    """Solicita un ID y muestra los datos del comentario correspondiente."""
    comment_id = pedir_entero('Ingrese el ID del comentario: ')
    comment = get_comment_by_id(comment_id)

    if comment:
        print(f'Datos del comentario {comment_id}:')
        for clave, valor in comment.items():
            print(f'  {clave}: {valor}')


def crear_comment():
    """Solicita los datos y crea el comentario."""
    post_id = pedir_entero('Ingrese el ID del post: ')
    name = pedir_texto('Ingrese el nombre: ')
    email = pedir_email('Ingrese el email: ')
    body = pedir_texto('Ingrese el contenido del comentario: ')
    post_comments(post_id, name, email, body)


def actualizar_comment():
    """Solicita el ID y los datos nuevos, y actualiza el comentario."""
    comment_id = pedir_entero('Ingrese el ID del comentario a actualizar: ')
    post_id = pedir_entero('Ingrese el ID del post: ')
    name = pedir_texto('Ingrese el nombre: ')
    email = pedir_email('Ingrese el email: ')
    body = pedir_texto('Ingrese el contenido del comentario: ')
    update_comment(comment_id, post_id, name, email, body)


def eliminar_comment():
    """Solicita el ID y elimina el comentario."""
    comment_id = pedir_entero('Ingrese el ID del comentario a eliminar: ')
    delete_comment(comment_id)
