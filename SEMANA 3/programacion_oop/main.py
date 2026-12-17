# Tarea Semana 3: Programa principal de Programación Orientada a Objetos
# Importamos la clase Mascota desde el archivo mascota.py.

from mascota import Mascota


def solicitar_datos(numero):
    """Solicita por teclado los datos necesarios para crear una mascota."""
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

    return nombre, especie, edad


def main():
    print("====================================")
    print(" SISTEMA DE REGISTRO DE MASCOTAS")
    print(" PROGRAMACIÓN ORIENTADA A OBJETOS")
    print("====================================")

    # Solicitamos los datos y creamos dos objetos de la clase Mascota.
    datos1 = solicitar_datos(1)
    mascota1 = Mascota(datos1[0], datos1[1], datos1[2])

    datos2 = solicitar_datos(2)
    mascota2 = Mascota(datos2[0], datos2[1], datos2[2])

    # Ejecutamos los métodos de cada objeto.
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


# Punto de entrada del programa.
if __name__ == "__main__":
    main()

