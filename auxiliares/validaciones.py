"""Funciones auxiliares para solicitar y validar los datos ingresados por el usuario."""


def pedir_texto(mensaje):
    """Solicita un texto y repite la pregunta mientras esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('El dato no puede estar vacío.')


def pedir_entero(mensaje):
    """Solicita un número entero mayor que 0 (por ejemplo, un ID) y lo devuelve."""
    while True:
        valor = input(mensaje).strip()
        if valor == '':
            print('El dato no puede estar vacío.')
        elif not valor.isdecimal():
            print('Debe ingresar solo números enteros.')
        elif int(valor) <= 0:
            print('El número debe ser mayor que 0.')
        else:
            return int(valor)


def pedir_email(mensaje):
    """Solicita un email con un formato básico válido."""
    while True:
        email = pedir_texto(mensaje)
        if '@' in email and '.' in email.split('@')[-1] and ' ' not in email:
            return email
        print('El email ingresado no es válido.')


def pedir_si_no(mensaje):
    """Solicita una respuesta s/n y devuelve True o False."""
    while True:
        respuesta = input(f'{mensaje} (s/n): ').strip().lower()
        if respuesta == 's':
            return True
        if respuesta == 'n':
            return False
        print("Debe ingresar 's' o 'n'.")
