class Producto:
    """Representa un plato, bebida u otro producto disponible en el restaurante."""

    def __init__(self, codigo, nombre, precio, categoria, disponible=True):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = float(precio)
        self.categoria = categoria
        self.disponible = disponible

    def cambiar_disponibilidad(self, estado):
        """Activa o desactiva la disponibilidad del producto."""
        self.disponible = bool(estado)

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Código: {self.codigo} | {self.nombre} | {self.categoria} | ${self.precio:.2f} | {estado}"

    def __str__(self):
        return f"{self.nombre} (${self.precio:.2f})"
