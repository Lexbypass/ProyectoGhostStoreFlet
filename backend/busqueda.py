import re
from unicodedata import normalize, combining


EQUIVALENCIAS = {
    "tarjetas": "tarjeta", "graficas": "grafica", "gpu": "grafica",
    "monitores": "monitor", "teclados": "teclado", "mecanicos": "mecanico",
    "raton": "mouse", "ratones": "mouse", "mouses": "mouse", "mice": "mouse",
    "laptops": "laptop", "portatil": "laptop", "portatiles": "laptop",
}


def normalizar(texto):
    texto = "".join(letra for letra in normalize("NFD", texto.casefold())
                    if not combining(letra))
    return " ".join(re.findall(r"[a-z0-9]+", texto.replace("m.2", "m2")))


def buscar_productos(productos, consulta):
    terminos = [EQUIVALENCIAS.get(palabra, palabra)
                for palabra in normalizar(consulta).split()]
    if not terminos:
        return []
    resultados = []
    for producto in productos:
        nombre = normalizar(producto["nombre"])
        categoria = normalizar(producto["categoria"])
        texto = " ".join((nombre, categoria, normalizar(producto["descripcion"])))
        texto = " ".join(EQUIVALENCIAS.get(palabra, palabra) for palabra in texto.split())
        if "grafica" in terminos:
            familia_grafica = {"grafica", "rtx", "radeon", "arc"}.intersection(nombre.split())
            if categoria != "componentes de pc" or not familia_grafica:
                continue
            texto += " tarjeta grafica"
        if {"ssd", "m2"}.intersection(terminos) and categoria != "almacenamiento":
            continue
        if all(termino in texto for termino in terminos):
            resultados.append(producto)
    return resultados


def filtrar_categoria(productos, categoria):
    clave = normalizar(categoria)
    if clave == "ofertas":
        return [producto for producto in productos if producto["destacado"]]
    if clave == "gaming":
        return [producto for producto in productos if normalizar(producto["categoria"]) == clave
                or {"gaming", "gamer"}.intersection(
                    normalizar(f'{producto["nombre"]} {producto["descripcion"]}').split()
                )]
    if clave in {"componentes", "componentes de pc"}:
        categorias = {"componentes de pc", "almacenamiento"}
    else:
        categorias = {clave}
    return [producto for producto in productos if normalizar(producto["categoria"]) in categorias]
