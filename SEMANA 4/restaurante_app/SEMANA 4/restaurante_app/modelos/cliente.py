class Cliente:
    """Representa a una persona registrada en el restaurante."""

    def __init__(self, identificacion, nombre, telefono):
        self.identificacion = identificacion
        self.nombre = nombre
        self.telefono = telefono

    def actualizar_telefono(self, nuevo_telefono):
        self.telefono = nuevo_telefono

    def mostrar_informacion(self):
        return (
            f"Identificación: {self.identificacion} | "
            f"Nombre: {self.nombre} | Teléfono: {self.telefono}"
        )

    def __str__(self):
        return f"{self.nombre} ({self.identificacion})"
