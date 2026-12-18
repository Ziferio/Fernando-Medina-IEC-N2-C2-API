"""Presentación e interacción con el usuario para el recurso todos."""

from prettytable import PrettyTable

from auxiliares import pedir_entero, pedir_texto, pedir_email, pedir_si_no
from negocio import (
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
    delete_todo
)


def obtener_todos():
    """Muestra todos las tareas en una tabla."""
    tabla = PrettyTable()
    tabla = get_todos(tabla)

    if tabla.rows:
        print(tabla)


def obtener_todo_por_id():
    """Solicita un ID y muestra los datos de la tarea correspondiente."""
    todo_id = pedir_entero('Ingrese el ID de la tarea: ')
    todo = get_todo_by_id(todo_id)

    if todo:
        print(f'Datos de la tarea {todo_id}:')
        for clave, valor in todo.items():
            print(f'  {clave}: {valor}')


def crear_todo():
    """Solicita los datos y crea la tarea."""
    user_id = pedir_entero('Ingrese el ID del usuario: ')
    title = pedir_texto('Ingrese el título: ')
    completed = pedir_si_no('¿La tarea está completada?')
    post_todos(user_id, title, completed)


def actualizar_todo():
    """Solicita el ID y los datos nuevos, y actualiza la tarea."""
    todo_id = pedir_entero('Ingrese el ID de la tarea a actualizar: ')
    user_id = pedir_entero('Ingrese el ID del usuario: ')
    title = pedir_texto('Ingrese el título: ')
    completed = pedir_si_no('¿La tarea está completada?')
    update_todo(todo_id, user_id, title, completed)


def eliminar_todo():
    """Solicita el ID y elimina la tarea."""
    todo_id = pedir_entero('Ingrese el ID de la tarea a eliminar: ')
    delete_todo(todo_id)
