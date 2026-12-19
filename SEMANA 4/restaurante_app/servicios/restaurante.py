class Restaurante:
    """Administra los productos y clientes registrados en el sistema."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        # Evita registrar dos productos con el mismo código.
        for existente in self.productos:
            if existente.codigo == producto.codigo:
                print(f"No se agregó: ya existe el producto {producto.codigo}.")
                return
        self.productos.append(producto)
        print(f"Producto agregado: {producto}")

    def agregar_cliente(self, cliente):
        # La identificación funciona como dato único del cliente.
        for existente in self.clientes:
            if existente.identificacion == cliente.identificacion:
                print(f"No se agregó: el cliente {cliente.identificacion} ya existe.")
                return
        self.clientes.append(cliente)
        print(f"Cliente registrado: {cliente}")

    def mostrar_productos(self):
        print("\n--- PRODUCTOS DEL RESTAURANTE ---")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(producto.mostrar_informacion())

    def mostrar_clientes(self):
        print("\n--- CLIENTES REGISTRADOS ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())

    def buscar_producto(self, codigo):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def __str__(self):
        return (
            f"Restaurante: {self.nombre} | "
            f"Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"
        )
