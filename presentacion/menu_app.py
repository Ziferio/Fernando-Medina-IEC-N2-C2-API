from auxiliares import (
    menu_principal,
    menu_posts,
    menu_comments,
    menu_albums,
    menu_photos,
    menu_todos,
    menu_users,
    nombre_app
)

from presentacion.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)

from presentacion.presentacion_comments import (
    obtener_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment
)

from presentacion.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)

from presentacion.presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo
)

from presentacion.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo
)

from presentacion.presentacion_users import (
    obtener_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user
)


def cargar_menu_principal():
    """Muestra el menú principal y deriva a cada sub menú."""
    print(nombre_app)
    print('=' * len(nombre_app) + '\n')

    while True:
        for numero,opcion in menu_principal.items():
            print(f'[{numero}] {opcion}')

        opcion_principal = input(f'\nSeleccione su opción [0-{len(menu_principal)-1}]: ').strip()

        match opcion_principal:
            case '1':
                cargar_sub_menu(
                    menu_posts,
                    obtener_posts,
                    obtener_post_por_id,
                    crear_post,
                    actualizar_post,
                    eliminar_post
                )
            case '2':
                cargar_sub_menu(
                    menu_comments,
                    obtener_comments,
                    obtener_comment_por_id,
                    crear_comment,
                    actualizar_comment,
                    eliminar_comment
                )
            case '3':
                cargar_sub_menu(
                    menu_albums,
                    obtener_albums,
                    obtener_album_por_id,
                    crear_album,
                    actualizar_album,
                    eliminar_album
                )
            case '4':
                cargar_sub_menu(
                    menu_photos,
                    obtener_photos,
                    obtener_photo_por_id,
                    crear_photo,
                    actualizar_photo,
                    eliminar_photo
                )
            case '5':
                cargar_sub_menu(
                    menu_todos,
                    obtener_todos,
                    obtener_todo_por_id,
                    crear_todo,
                    actualizar_todo,
                    eliminar_todo
                )
            case '6':
                cargar_sub_menu(
                    menu_users,
                    obtener_users,
                    obtener_user_por_id,
                    crear_user,
                    actualizar_user,
                    eliminar_user
                )
            case '0':
                print('Saliendo de la app...\n')
                break
            case _:
                print('Opción ingresada NO corresponde...\nIngrese nuevamente.\n')


def cargar_sub_menu(sub_menu, consultar_todos, consultar_por_id, crear, actualizar, eliminar):
    """Muestra un sub menú CRUD y ejecuta la función de la opción elegida."""
    while True:
        print()
        for numero,opcion in sub_menu.items():
            print(f'[{numero}] {opcion}')

        opcion_submenu = input(f'\nSeleccione su opción [1-{len(sub_menu)}]: ').strip()

        match opcion_submenu:
            case '1':
                consultar_todos()
            case '2':
                consultar_por_id()
            case '3':
                crear()
            case '4':
                actualizar()
            case '5':
                eliminar()
            case '6':
                print('Volviendo al menú principal...\n')
                break
            case _:
                print('Opción ingresada NO corresponde...\nIngrese nuevamente.')
