from usariios import*

def mostrar_datos(usuario):

    print(f"ID: {usuario[0]}")
    print(f"Nombre: {usuario[4]}")
    print(f"Apellido: {usuario[5]}")
    print(f"Edad: {usuario[6]}")
    print(f"Nacionalidad: {usuario[7]}")
    print(f"DNI: {usuario[8]}")
    print(f"Fecha registro: {usuario[9]}")





def menu_jugador(usuario):

    opcion = 0

    while opcion != 5:

        print("\n--- MENU JUGADOR ---")
        print("1- Ver datos personales")
        print("2- Jugar juego 1")
        print("3- Jugar juego 2")
        print("4- Ver puntajes")
        print("5- Cerrar sesión")

        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            mostrar_datos(usuario)

        elif opcion == 2:
            print("Juego 1 en construcción")

        elif opcion == 3:
            print("Juego 2 en construcción")

        elif opcion == 4:
            print("Puntajes en construcción")

        elif opcion == 5:
            print("Sesión cerrada")
#menu_jugador(usuarios[0])