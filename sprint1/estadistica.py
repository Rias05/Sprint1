from usariios import*
from validaciones import*



def promedio_edad(lista):

    suma = 0

    for i in range(len(lista)):
        suma += lista[i][6]

    promedio = suma / len(lista)

    return promedio


def usuario_mas_joven(lista):

    joven = lista[0][6]

    for i in range(len(lista)):

        if lista[i][6] < joven:
            joven = lista[i][6]

    return joven
#print(usuario_mas_joven(usuarios))

def usuario_mas_viejo(lista):

    viejo = lista[0][6]

    for i in range(len(lista)):

        if lista[i][6] > viejo:
            viejo = lista[i][6]  

    return viejo



def cantidad_usuarios(lista):

    return len(lista)



def mayores_por_edad(lista, edad):

    contador = 0

    for i in range(len(lista)) :

        if lista[i][6] > edad:
            contador += 1

    return contador



def buscar_nombre(lista, nombre):

    existe = False

    for i  in  range(len(lista)):

        if lista[i][4] == nombre:
            existe = True
    if existe:
        print("existe el usuario")
    else:
        print("no existe el usuario")

    return existe


def mostrar_usuarios(lista):

    for i in range(len(lista)):

        print("ID:", lista[i][0])
        print("Mail:", lista[i][1])
        print("Rol:", lista[i][3])
        print("Nombre:", lista[i][4])
        print("Apellido:", lista[i][5])
        print("Edad:", lista[i][6])
        print("Nacionalidad:", lista[i][7])
        print("DNI:", lista[i][8])
        print("Fecha registro:", lista[i][9])
        print("Activo:", lista[i][10])
        print("-------------------")

def mostrar_usuario(usuario):

    print("ID:", usuario[0])
    print("Mail:", usuario[1])
    print("Rol:", usuario[3])
    print("Nombre:", usuario[4])
    print("Apellido:", usuario[5])
    print("Edad:", usuario[6])
    print("Nacionalidad:", usuario[7])
    print("DNI:", usuario[8])
    print("Fecha registro:", usuario[9])
    print("Activo:", usuario[10])

def menu_estadisticas(lista_usuarios):

    opcion = 0

    while opcion != 8:
        print("\n--- ESTADISTICAS ---")
        print("1- Promedio de edad de los usarios")
        print("2- Usuario más joven")
        print("3- Usuario de mayor edad")
        print("4- Cantidad total de usuarios")
        print("5- Mostrar la cantidad de usuarios mayores de una edad determinada (por ejemplo, mayores de 18 años) ")
        print("6- Buscar usuario por nombre")
        print("7- Mostrar todos los usuarios")
        print("8- Volver")


        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:

            print("Promedio de edad:", promedio_edad(lista_usuarios))

        elif opcion == 2:

            joven = usuario_mas_joven(lista_usuarios)

            print("Usuario más joven:")
            mostrar_usuario(joven)

        elif opcion == 3:

            viejo = usuario_mas_viejo(lista_usuarios)

            print("Usuario de mayor edad:")
            mostrar_usuario(viejo)

        elif opcion == 4:

            print("Cantidad total de usuarios:",
            cantidad_usuarios(lista_usuarios))

        elif opcion == 5:

            edad = int(input("Ingrese la edad: "))

            print("Cantidad:",
                mayores_por_edad(lista_usuarios, edad))

        elif opcion == 6:

            nombre = get_string("INGRSE NOMBRE","ERROR, INGRESE NUEVAMENTE EL NOMBRE",1000)

            buscar_nombre(usuarios,nombre)

        elif opcion == 7:

            mostrar_usuarios(lista_usuarios)

        elif opcion == 8:

            print("Volviendo al menú administrador")

        else:

            print("Opción inválida")
