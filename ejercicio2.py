estudiantes = {}

def mostrar_menu():
    print("\n--- Sistema de Gestión de Estudiantes ---")
    print("1. Agregar un nuevo estudiante")
    print("2. Mostrar lista de estudiantes")
    print("3. Buscar un estudiante")
    print("4. Eliminar un estudiante")
    print("5. Salir")
    print("---------------------------------------")

def agregar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ").strip().title()
    
    while True:
        try:
            calificacion = float(input(f"Ingrese la calificación de {nombre}: "))
            if 0 <= calificacion <= 100:
                break
            else:
                print("La calificación debe estar entre 0 y 100.")
        except ValueError:
            print("Entrada no válida. Ingrese un número para la calificación.")

    estudiantes[nombre] = calificacion
    print("Estudiante agregado exitosamente.")

def mostrar_estudiantes():

    if estudiantes:
        print("\n--- Lista de Estudiantes ---")
        for nombre, calificacion in estudiantes.items():
            print(f"{nombre}: {calificacion}")
    else:
        print("La lista de estudiantes está vacía.")

def buscar_estudiante():
    nombre = input("Ingrese el nombre del estudiante a buscar: ").strip().title()
    
    if nombre in estudiantes:
        calificacion = estudiantes[nombre]
        print(f"{nombre} tiene una calificación de {calificacion}.")
    else:
        print(f"El estudiante '{nombre}' no se encontró en la lista.")

def eliminar_estudiante():
    nombre = input("Ingrese el nombre del estudiante a eliminar: ").strip().title()
    
    if nombre in estudiantes:
        del estudiantes[nombre]
        print(f"Estudiante {nombre} eliminado exitosamente.")
    else:
        print(f"El estudiante '{nombre}' no se encontró en la lista.")

def ejecutar_programa():
    while True:
        mostrar_menu()
        
        seleccion = input("Selecciona una opción: ").strip()
        
        if seleccion == '1':
            agregar_estudiante()
        elif seleccion == '2':
            mostrar_estudiantes()
        elif seleccion == '3':
            buscar_estudiante()
        elif seleccion == '4':
            eliminar_estudiante()
        elif seleccion == '5':
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, selecciona un número del 1 al 5.")

if __name__ == "__main__":
    ejecutar_programa()