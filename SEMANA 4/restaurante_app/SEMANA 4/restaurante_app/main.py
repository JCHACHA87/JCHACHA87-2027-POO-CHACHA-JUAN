# Archivo principal: crea los objetos y demuestra el funcionamiento del sistema.
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    restaurante = Restaurante("Sabores de la Amazonía")

    # Se crean objetos de la clase Producto.
    producto1 = Producto("P001", "Seco de pollo", 4.50, "Plato fuerte")
    producto2 = Producto("P002", "Jugo de naranjilla", 1.50, "Bebida")
    producto3 = Producto("P003", "Maito de pescado", 6.00, "Plato típico")

    # Se crean objetos de la clase Cliente.
    cliente1 = Cliente("1700000001", "Ana López", "0991234567")
    cliente2 = Cliente("1700000002", "Carlos Pérez", "0987654321")

    # Los objetos se agregan al servicio principal.
    print("=== SISTEMA DE GESTIÓN DEL RESTAURANTE ===")
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    # Se demuestra un cambio en la información de un producto.
    producto2.cambiar_disponibilidad(False)

    # Se consulta un producto por su código.
    encontrado = restaurante.buscar_producto("P003")
    print("\nBúsqueda de producto:")
    if encontrado:
        print("Producto encontrado:", encontrado)
    else:
        print("No existe un producto con ese código.")

    # Se muestra la información almacenada.
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()
    print("\nResumen:", restaurante)


if __name__ == "__main__":
    main()
