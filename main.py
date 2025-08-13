nombres = []

def Menu():

    print("-MENU DE USUARIO-")
    print("1.Sumar")
    print("2.Restar")
    print("3.Guardar Nombres")
    print("4.Buscar un Nombre")
    print("5.Salir")

    print("\nPresione el numero segun la opcion que desea ejecutar: ")

def sumar(num1, num2):
    suma = num1 + num2
    return suma

def restar(num1, num2):
    restar = num1 - num2
    return restar

def guardar(nombre):

    nombres.append(nombre)
    print(f"El nombre {nombre} ha sido guardado con éxito.")

def buscar(nombre):
    if nombre in nombres:
        print(f" El nombre {nombre} SÍ está en la lista.")
    else:
        print(f" El nombre {nombre} NO está en la lista.")



while True:

    Menu()

    opcion = int(input())

    confirmacion = input(f"Eligio la opcion {opcion}, presione 1 para confirmar o presione cualquier otra tecla para cancelar")

    if confirmacion == "1":
        match opcion:
            case 1:
                print("Opcion 1: Sumador de dos Numeros")

                num1= int(input("Ingrese el primer numero que desea sumar: "))
                num2= int(input("Ingrese el segundo numero que desea sumar: "))

                confirmacionSuma = input("presione 1 para confirmar la operacion o presione cualquier otra tecla para cancelar")
                if confirmacionSuma == "1":

                    resultado = sumar(num1,num2)
                    print(f"\nEl resultado de la suma de {num1} + {num2} = {resultado}")
                    print("Regresando al menu principal")

                else:
                    print("\nRegresando al menu principal")


            case 2:
                print("Opcion 2: Restar dos Numeros")

                num1 = int(input("Ingrese el primer numero que desea Restar: "))
                num2 = int(input("Ingrese el segundo numero que desea Restar: "))

                confirmacionResta = input("presione 1 para confirmar la operacion o presione cualquier otra tecla para cancelar")

                if confirmacionResta == "1":
                    resultado = restar(num1, num2)
                    print(f"\nEl resultado de la resta de {num1} - {num2} = {resultado}")
                    print("Regresando al menu principal")
                else:
                    print("\nRegresando al menu principal")

            case 3:
                print("Opcion 3: Guardar Nombres")

                nombre = input("Ingrese el nombre que desea Guardar: ")

                confirmacionGuardar = input("presione 1 para confirmar la operacion o presione cualquier otra tecla para cancelar")

                if confirmacionGuardar == "1":
                    guardar(nombre)
                else:
                    print("\nRegresando al menu principal")

            case 4:
                print("Opción 4: Buscar un Nombre")
                nombre = input("Ingrese el nombre a buscar: ")

                confirmacionBuscar = input("presione 1 para confirmar la operacion o presione cualquier otra tecla para cancelar")

                if confirmacionBuscar == "1":
                    buscar(nombre)
                else:
                    print("\nRegresando al menu principal")

            case 5:
                print("Saliendo del programa...")
                break


    else:
        print("Regresesando al menu principal...")

