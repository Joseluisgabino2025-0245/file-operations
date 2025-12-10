def crear_archivo():
    nombre_archivo = input("Ingrese el nombre del archivo (con .txt): ")

    try:
        with open(nombre_archivo, "w") as f:
            f.write("NOMBRE: \n")
            f.write("MATRICULA: \n")
            f.write("CORREO: \n")
            f.write("TELEFONO: \n")
        print("Archivo creado correctamente.")
        return nombre_archivo
    except:
        print("Error al crear el archivo.")
        return None


def guardar_registros(nombre_archivo):
    if nombre_archivo is None:
        print("Primero debe crear un archivo.")
        return

    nombre = input("Ingrese el nombre: ")
    matricula = input("Ingrese la matrícula: ")
    correo = input("Ingrese el correo: ")
    telefono = input("Ingrese el teléfono: ")

    try:
        with open(nombre_archivo, "w") as f:
            f.write(f"NOMBRE: {nombre}\n")
            f.write(f"MATRICULA: {matricula}\n")
            f.write(f"CORREO: {correo}\n")
            f.write(f"TELEFONO: {telefono}\n")
        print("Registros guardados con éxito.")
    except:
        print("Error al guardar los registros.")


def leer_archivo(nombre_archivo):
    if nombre_archivo is None:
        print("Primero debe crear un archivo.")
        return

    try:
        with open(nombre_archivo, "r") as f:
            print("\n--- CONTENIDO DEL ARCHIVO ---")
            print(f.read())
    except:
        print("Error al leer el archivo.")


def actualizar_nombre(nombre_archivo):
    if nombre_archivo is None:
        print("Primero debe crear un archivo.")
        return

    nuevo_nombre = input("Ingrese el nuevo nombre: ")

    try:
        # Leer líneas del archivo
        with open(nombre_archivo, "r") as f:
            lineas = f.readlines()

        # Reescribir cambiando solo la línea del nombre
        with open(nombre_archivo, "w") as f:
            for linea in lineas:
                if linea.startswith("NOMBRE:"):
                    f.write(f"NOMBRE: {nuevo_nombre}\n")
                else:
                    f.write(linea)

        print("Nombre actualizado correctamente.")
    except:
        print("Error al actualizar el nombre.")


def menu():
    archivo = None

    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Crear archivo")
        print("2. Guardar registros")
        print("3. Leer archivo")
        print("4. Actualizar nombre")
        print("5. Cerrar programa")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            archivo = crear_archivo()
        elif opcion == "2":
            guardar_registros(archivo)
        elif opcion == "3":
            leer_archivo(archivo)
        elif opcion == "4":
            actualizar_nombre(archivo)
        elif opcion == "5":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida, intente de nuevo.")


menu()
