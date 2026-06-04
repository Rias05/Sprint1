from estadistica import menu_estadisticas

from validaciones import*

def modificar_usuario(lista):

    id_buscar = int(input("Ingrese el ID del usuario: "))

    for i in range(len(lista)):

        if lista[i][0] == id_buscar:

            print("1- Mail")
            print("2- Contraseña")
            print("3- Nombre")
            print("4- Apellido")
            print("5- Edad")
            print("6- Nacionalidad")
            print("7- DNI")
            print("8- Rol")

            opcion = int(input("Ingrese una opción: "))

            if opcion == 1:
                lista[i][1] = input("Nuevo mail: ")

            elif opcion == 2:
                lista[i][2] = input("Nueva contraseña: ")

            elif opcion == 3:
                lista[i][4] = get_string("Ingrese nombre: ","error, Ingrese nombre: ",1000)

            elif opcion == 4:
                lista[i][5] = get_string("Ingrese apelliido: ","error, Ingrese apellido: ",1000)

            elif opcion == 5:
                lista[i][6] = validar_ingreso_rangoint(1,100,"ingrese su edad:")
            elif opcion == 6:
                lista[i][7] = get_string("Ingrese nacionalidad: ","error, Ingrese nacionalidad: ",1000)

            elif opcion == 7:
                lista[i][8] = validar_ingreso_rangoint(1000000, 99999999,"Ingrese DNI")

            elif opcion == 8:
                lista[i][3] = input("Nuevo rol (admin/jugador): ")

            print("Usuario modificado correctamente")

def eliminar_usuario(lista:list):

    id_buscar = int(input("Ingrese el ID del usuario a eliminar: "))
    usuario = 0

    for i in range(len(lista)):

        if lista[i][0] == id_buscar:
            usuario = i
            print("Usuario eliminado correctamente")
    lista.pop(usuario)
def menu_admin(lista_usuarios):

    opcion = 0

    while opcion != 4:

        print("\n--- MENU ADMINISTRADOR ---")
        print("1- Ver estadísticas")
        print("2- Modificar usuario")
        print("3- Eliminar usuario")
        print("4- Cerrar sesión")

        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            menu_estadisticas(lista_usuarios)

        elif opcion == 2:
            modificar_usuario(lista_usuarios)

        elif opcion == 3:
            eliminar_usuario(lista_usuarios)

        elif opcion == 4:
            print("Sesión cerrada")