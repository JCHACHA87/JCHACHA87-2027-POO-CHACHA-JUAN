# Programa: Registro de estudiantes
# Asignatura: Programación Orientada a Objetos

# Definición de la clase
class Estudiante:

    # Constructor de la clase
    def __init__(self, nombre, edad, carrera, promedio):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.promedio = promedio

    # Método 1: Presentar información del estudiante
    def presentar_informacion(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)
        print("Promedio:", self.promedio)

    # Método 2: Verificar estado académico
    def verificar_estado(self):
        if self.promedio >= 7:
            print("Estado: Aprobado")
        else:
            print("Estado: Reprobado")


# Creación de dos objetos
estudiante1 = Estudiante("Carlos", 20, "Ingeniería Ambiental", 8.5)

estudiante2 = Estudiante("María", 22, "Ingeniería Agropecuaria", 6.5)


# Mostrar información del primer estudiante
print("=== ESTUDIANTE 1 ===")
estudiante1.presentar_informacion()
estudiante1.verificar_estado()

print("\n=== ESTUDIANTE 2 ===")
estudiante2.presentar_informacion()
estudiante2.verificar_estado()