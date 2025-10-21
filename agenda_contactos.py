


def mostra_menu():
    print("\nAgenda de contactos: ")
    print("1. Agregar nuevo contacto")
    print("2. Eliminar contacto existente")
    print("3. Buscar contacto")
    print("4. Lista de contactos")
    print("5. salir del programa")
    print("\n")

def agegar_contacto(agenda):
    nombre = input("introduzca el nombre del contacto: ")
    telefono = input("ingreza el telefono del contacto")
    email = input("ingreza el email  del contacto")
    agenda[nombre] = {"telefono":telefono,"email":email}
    print(f"¡Se ha agregado el contacto{nombre} correctamente!")

def eliminar_contacto(agenda):
    nombre = input("Ingrese el nombre de la agenda a eliminar: ")
    if nombre in agenda:
        del agenda[nombre]
        print(f"El contacto de {nombre} ha sido eliminado correctamente")
    else:
        print(f"No se ha encontrado un contacto comn el nombre{nombre}")

def bucar_contacto(agenda):
    nombre = input("ingresa el nombre del contacto que esta buscanco: ")
    if nombre in agenda:
        print(f"Nombre: {nombre}")
        print(f"Telefono: {agenda[nombre]["telefono"]}")
        print(f"Email: {agenda[nombre["email"]]}")
    else:
        print(f"El contacto nombre {nombre} no ha sido encontradoen la agenda")  

def lista_contactos(agenda):
    if agenda:
        print("\nLista de contactos: ")
        for nombre,info in agenda.items():
            print(f"Nombre: {nombre}")
            print(f"Telefono: {info["telefono"]}")
            print(f"Email: {info["email"]}")
            print("*"*20)



def agenda_contacto():
    agenda = {}

    while True:
        mostra_menu()
        opcion = int(input("Eleja una opcion: "))
        print("\n")
        if opcion == 1:
            agegar_contacto(agenda)
        elif opcion == 2:
            eliminar_contacto(agenda)
        elif opcion == 3:
            bucar_contacto(agenda)
        elif opcion == 4:
            lista_contactos(agenda)
        elif opcion == 5:
            print("Saliendo de la agenda de contactos")
            break
        else:
            print("Seleccione una opcion valida (1 al 5)")

agenda_contacto()