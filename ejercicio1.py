def manipular_lista_ejemplo():
    while True:
        try:
            entrada = input("Ingrese una lista de números enteros separados por comas: ")
            lista_str = [x.strip() for x in entrada.split(',')]
            lista_numeros = [int(x) for x in lista_str]
            break
        except ValueError:
            print("Error: Asegúrate de ingresar solo números enteros separados por comas. Inténtalo de nuevo.")
        except Exception:
             print("Error en la entrada. Inténtalo de nuevo.")

    print("-" * 30)

    longitud = len(lista_numeros)
    print(f"Longitud de la lista: {longitud}")

    suma = sum(lista_numeros)
    print(f"Suma de todos los números en la lista: {suma}")

    print("-" * 30)

    while True:
        try:
            numero_a_verificar = int(input("Ingrese un número para verificar su presencia en la lista: "))
            
            if numero_a_verificar in lista_numeros:
                indice = lista_numeros.index(numero_a_verificar)
                print(f"El número {numero_a_verificar} está presente en la posición {indice} de la lista.")
            else:
                print(f"El número {numero_a_verificar} NO está presente en la lista.")
            break
        except ValueError:
            print("Error: Ingresa un número entero válido para la verificación.")

    print("-" * 30)

    if lista_numeros:
        lista_numeros.pop()
        print(f"Lista actualizada después de eliminar el último elemento: {lista_numeros}")
    else:
        print("La lista está vacía, no se puede eliminar el último elemento.")

if __name__ == "__main__":
    manipular_lista_ejemplo()