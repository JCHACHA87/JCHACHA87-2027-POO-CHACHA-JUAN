# Tarea Semana 3: Programación Orientada a Objetos
# Clase que representa a una mascota.

class Mascota:
    """Representa una mascota con nombre, especie y edad."""

    def __init__(self, nombre, especie, edad):
        # Atributos de cada objeto Mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota."""
        print("\\n--- Información de la mascota ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido de acuerdo con la especie."""
        especie = self.especie.lower()

        sonidos = {
            "perro": "Guau, guau",
            "gato": "Miau",
            "vaca": "Muuu",
            "oveja": "Beeee",
            "pato": "Cuac, cuac",
            "gallina": "Clo, clo",
            "ave": "Pío, pío"
        }

        sonido = sonidos.get(especie, "Esta especie tiene un sonido característico.")
        print(f"{self.nombre} ({self.especie}) hace: {sonido}")