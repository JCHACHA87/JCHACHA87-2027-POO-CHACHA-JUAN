# Tarea Semana 3: Programación tradicional
# Sistema para registrar y mostrar información de mascotas.
# Este programa utiliza variables y funciones; no define clases.

def registrar_mascota(numero):
    """Solicita por teclado los datos de una mascota y los devuelve."""
    print(f"\\n--- Registro de la mascota {numero} ---")
    nombre = input("Ingrese el nombre: ").strip()
    especie = input("Ingrese la especie: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida utilizando números.")

    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }


def mostrar_informacion(mascota, numero):
    """Muestra de forma organizada los datos de una mascota."""
    print(f"\\n--- Información de la mascota {numero} ---")
    print(f"Nombre:  {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad:    {mascota['edad']} años")


def main():
    print("====================================")
    print(" SISTEMA DE REGISTRO DE MASCOTAS")
    print("     PROGRAMACIÓN TRADICIONAL")
    print("====================================")

    # Se registran dos mascotas mediante funciones.
    mascota1 = registrar_mascota(1)
    mascota2 = registrar_mascota(2)

    # Se muestra la información ingresada.
    mostrar_informacion(mascota1, 1)
    mostrar_informacion(mascota2, 2)


# Punto de entrada del programa.
if __name__ == "__main__":
    main()
