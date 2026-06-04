from usariios import*
from menu_usuario import menu_jugador
from usuario_administrador import menu_admin
from validaciones import*
def mostrar_menu():
    
    print("\n===== ARCADE =====")
    print("1- Registrarse")
    print("2- Iniciar sesión")
    print("3- Salir")




## sistema de acceso
def iniciar_sesion(lista_usarios:list):
    mail = input("Ingrese mail: ")
    password = input("Ingrese contraseña: ")
    validado = False
    retorno = None
    for i in range(len(lista_usarios)):
        if mail == lista_usarios[i][1] and password == lista_usarios[i][2]:
                validado = True
                retorno = lista_usarios[i]
    if validado:
        print("usario encontrado")
    else:
        print("usario no encontrado")
    return retorno

def registrarse(lista:list):

    mail = input("Ingrese mail: ")
    password = input("Ingrese contraseña: ")
    nombre = get_string("Ingrese nombre: ","error, Ingrese nombre: ",1000)
    apellido = get_string("Ingrese apelliido: ","error, Ingrese apellido: ",1000)
    edad = validar_ingreso_rangoint(1,100,"ingrese su edad:")
    nacionalidad = get_string("Ingrese nacionalidad: ","error, Ingrese nacionalidad: ",1000)
    dni = validar_ingreso_rangoint(1000000, 99999999,"Ingrese DNI")
    fecha_registro = input("Ingrese fecha de registro (AAAA-MM-DD): ")
    id_nuevo = len(lista) + 1
    rol = "jugador"
    activo = True

    nuevo_usuario = [
        id_nuevo,
        mail,
        password,
        rol,
        nombre,
        apellido,
        edad,
        nacionalidad,
        dni,
        fecha_registro,
        activo
    ]

    lista.append(nuevo_usuario)

    print("Usuario registrado correctamente")
def main():

    opcion = 0

    while opcion != 3:

        mostrar_menu()

        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:

            registrarse(usuarios)

        elif opcion == 2:

            usuario = iniciar_sesion(usuarios)
            if usuario[3] == "admin":

                menu_admin(usuarios)

            elif usuario[3] == "jugador":

                menu_jugador(usuario)

        elif opcion == 3:

            print("Saliendo del sistema")

        else:

            print("Opción inválida")


main()