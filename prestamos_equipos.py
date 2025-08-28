equipos = [
    {"CPU" : "disponible"},
    {"mose" : "prestado"},
    {"celular" : "disponibles"},
    {"x-box" : "prestado"},
]
def menu():
#La función deberá ofrecer un **menú interactivo** que permita al usuario elegir entre las opciones principales del sistema:
    print("bienvenido al sistema de gestion de equipos")
    print("1. Ver equipos disponibles")
    print("2. Registrar préstamo")
    print("3. Devolver equipo")
    print("4. Ver historial de préstamos")
    print("5. Agregar nuevo equipo")
    print("6. Salir del programa")
    opcion = int(input("Que opcion va a elegir?"))
    if ( opcion < 1):
        print("no hay ningun numero negativo o igual a cero dentro de las opciones")
    if ( opcion > 6):
        print("por favor ingrese un valor valido (1-6)")

    match opcion:
        case 1:
            return mostrar_equipos()
        case 2:
            return registrar_prestamo()
        case 3:
            return devolver_equipo()
        case 4:
            return ver_historial()
        case 5:
            return agregar_equipo()
        case 6:
            return mostrar_equipos()
#1. Ver equipos disponibles
#2. Registrar préstamo
#3. Devolver equipo
#4. Ver historial de préstamos
#5. Agregar nuevo equipo
#6. Salir del programa
#- Valida que la opción seleccionada sea correcta.
#- Llama a la función correspondiente según la opción elegida.
#- El programa debe repetirse hasta que el usuario seleccione **Salir**.  


def mostrar_equipos():

#Esta función debe mostrar en pantalla todos los equipos registrados en el sistema 
# y su estado actual (disponible o prestado).
#Recorre el diccionario de equipos.
#Muestra el nombre de cada equipo y su estado de disponibilidad.
def registrar_prestamo():

#Esta función permitirá registrar un nuevo préstamo de un equipo.
#Muestra primero la lista de equipos disponibles usando mostrar_equipos().
#Muestra primero la lista de equipos disponibles usando mostrar_equipos().
#- Valida que:
#- El equipo exista en el sistema.
#- El equipo esté **disponible**.
#- Solicita el **nombre del usuario** que hace el préstamo.
#- Guarda los datos en una **tupla inmutable** con el formato `(usuario, fecha)` y añádela a la lista de préstamos del equipo.
#- Cambia el estado del equipo a **no disponible**.
def devolver_equipo():
#Esta función permitirá marcar un equipo como **devuelto**.

#- Solicita al usuario el **nombre exacto** del equipo.
#- Valida que:
    #- El equipo exista.
    #- El equipo esté actualmente **prestado**.
#- Cambia su estado a **disponible** nuevamente.

def ver_historial():
#Esta función mostrará el **historial completo de préstamos** registrados en el sistema.

#- Recorre el diccionario de equipos.
#- Para cada equipo:
    #- Si tiene préstamos, muestra la lista de usuarios y fechas.
    #- Si no tiene préstamos registrados, indica "Sin préstamos registrados".

def agregar_equipo():
#Esta función permitirá agregar nuevos equipos al sistema.

#- Solicita al usuario el nombre del nuevo equipo.
#- Verifica que el equipo **no exista ya** en el diccionario.
#- Si es nuevo, agrégalo al inventario con:
    #- Estado `disponible = True`
    #- Lista de préstamos vacía.
#- Muestra un mensaje confirmando el registro exitoso.
