from decimal import Decimal


def obtener_producto_por_id(productos, producto_id):
    if not isinstance(producto_id, str):
        return None
    return next((producto for producto in productos if producto["id"] == producto_id), None)


def precio_unitario(producto):
    precio = producto["precio"]
    if type(precio) not in (int, float, Decimal):
        raise ValueError("El producto no tiene un precio válido.")
    importe = Decimal(str(precio))
    if not importe.is_finite() or importe < 0:
        raise ValueError("El producto no tiene un precio válido.")
    return importe


def agregar_producto(carrito, productos, producto_id, cantidad=1):
    if type(cantidad) is not int or cantidad <= 0:
        raise ValueError("La cantidad debe ser un entero positivo.")
    producto = obtener_producto_por_id(productos, producto_id)
    if producto is None:
        raise ValueError("El producto no está disponible.")
    precio_unitario(producto)
    carrito[producto_id] = carrito.get(producto_id, 0) + cantidad


def disminuir_producto(carrito, producto_id):
    if not isinstance(producto_id, str) or producto_id not in carrito:
        raise ValueError("El producto no está en el carrito.")
    if carrito[producto_id] == 1:
        raise ValueError("Usá Eliminar para quitar la última unidad.")
    carrito[producto_id] -= 1


def eliminar_producto(carrito, producto_id):
    if not isinstance(producto_id, str) or producto_id not in carrito:
        raise ValueError("El producto no está en el carrito.")
    del carrito[producto_id]


def resumen_carrito(carrito, productos):
    articulos = []
    unidades = 0
    total = Decimal("0.00")
    for producto_id, cantidad in carrito.items():
        producto = obtener_producto_por_id(productos, producto_id)
        if producto is None:
            raise ValueError("Un producto del carrito ya no está disponible.")
        precio = precio_unitario(producto)
        subtotal = precio * cantidad
        articulos.append((producto, cantidad, precio, subtotal))
        unidades += cantidad
        total += subtotal
    return articulos, unidades, total
