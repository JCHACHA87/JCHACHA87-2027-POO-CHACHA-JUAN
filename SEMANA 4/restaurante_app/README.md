# Sistema básico de gestión de restaurante

**Estudiante:** JUAN CARLOS CHACHA QUINDE  
**Asignatura:** Programación Orientada a Objetos  
**Actividad:** Semana 4 – Organización modular de un sistema orientado a objetos en Python

## Descripción del sistema

Este proyecto representa un sistema básico para administrar un restaurante. Permite registrar productos (platos y bebidas), registrar clientes, consultar productos por su código y mostrar la información almacenada. También permite cambiar la disponibilidad de un producto.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
├── main.py
└── README.md
```

## Responsabilidad de cada archivo

- **modelos/producto.py:** contiene la clase `Producto`, sus atributos, constructor, métodos y representación en texto.
- **modelos/cliente.py:** contiene la clase `Cliente`, con los datos de identificación, nombre y teléfono.
- **servicios/restaurante.py:** contiene la clase `Restaurante`, que administra las listas de productos y clientes y sus operaciones.
- **main.py:** es el punto de entrada. Importa las clases, crea objetos, los registra y muestra los resultados.
- **README.md:** documenta el propósito y la organización del proyecto.

## Ejecución

1. Abra la carpeta `restaurante_app` en PyCharm.
2. Verifique que estén las carpetas `modelos` y `servicios` y los archivos indicados.
3. Abra `main.py`.
4. Ejecute el archivo con **Run 'main'**.

No se necesitan librerías externas; el proyecto utiliza Python estándar.

## Conceptos de programación orientada a objetos aplicados

- **Clases y objetos:** `Producto`, `Cliente` y `Restaurante` son clases; en `main.py` se crean sus objetos.
- **Constructor `__init__`:** inicializa los atributos de cada objeto.
- **Atributos:** almacenan datos como nombre, precio, categoría, identificación y teléfono.
- **Métodos:** realizan acciones como registrar, buscar, mostrar y cambiar disponibilidad.
- **Método especial `__str__`:** devuelve una representación legible de los objetos.
- **Importaciones:** `main.py` importa las clases desde sus respectivos módulos.

## Reflexión

Organizar el programa en módulos permite que cada archivo tenga una responsabilidad definida. Los modelos representan los elementos del restaurante y el servicio administra sus operaciones, mientras que `main.py` coordina la ejecución. Esta separación facilita comprender, corregir y ampliar el programa sin concentrar todo el código en un solo archivo.
