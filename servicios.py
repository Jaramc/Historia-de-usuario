# MODULO DE SERVICIOS - FUNCIONES PARA GESTIONAR EL INVENTARIO
# Este modulo contiene todas las funciones para realizar operaciones CRUD
# (Crear, Leer, Actualizar, Eliminar) sobre el inventario

# FUNCION PARA AGREGAR UN PRODUCTO
def agregar_producto(inventario, nombre, precio, cantidad):
    """
    Agrega un nuevo producto al inventario
    
    Parametros:
        inventario (list): Lista de diccionarios con los productos
        nombre (str): Nombre del producto
        precio (float): Precio del producto
        cantidad (int): Cantidad en stock
    
    Retorna:
        bool: True si se agrego exitosamente, False si ya existe
    """
    # Verificamos si el producto ya existe en el inventario
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            print(f"Error: El producto '{nombre}' ya existe")
            return False
    
    # Creamos el nuevo producto como diccionario
    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    
    # Lo agregamos a la lista del inventario
    inventario.append(producto)
    print(f"Producto '{nombre}' agregado")
    return True

# FUNCION PARA MOSTRAR EL INVENTARIO
def mostrar_inventario(inventario):
    """
    Muestra todos los productos del inventario en formato tabla
    
    Parametros:
        inventario (list): Lista de diccionarios con los productos
    """
    # Verificamos si el inventario tiene productos
    if len(inventario) == 0:
        print("El inventario esta vacio")
        return
    
    # Mostramos encabezado de la tabla
    print(f"{'#':<5} {'Producto':<25} {'Precio':<15} {'Cantidad':<10}")
    
    # Mostramos cada producto en una fila
    for i, producto in enumerate(inventario, 1):
        print(f"{i:<5} {producto['nombre']:<25} {producto['precio']:<15.2f} {producto['cantidad']:<10}")

# FUNCION PARA BUSCAR UN PRODUCTO
def buscar_producto(inventario, nombre):
    """
    Busca un producto por nombre en el inventario
    
    Parametros:
        inventario (list): Lista de diccionarios con los productos
        nombre (str): Nombre del producto a buscar
    
    Retorna:
        dict o None: El producto si lo encuentra, None si no existe
    """
    # Recorremos todos los productos del inventario
    for producto in inventario:
        # Comparamos nombres sin distinguir mayusculas/minusculas
        if producto["nombre"].lower() == nombre.lower():
            return producto
    
    # Si no encontramos el producto, retornamos None
    return None

# FUNCION PARA ACTUALIZAR UN PRODUCTO
def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    """
    Actualiza el precio y/o cantidad de un producto existente
    
    Parametros:
        inventario (list): Lista de diccionarios con los productos
        nombre (str): Nombre del producto a actualizar
        nuevo_precio (float, opcional): Nuevo precio del producto
        nueva_cantidad (int, opcional): Nueva cantidad del producto
    
    Retorna:
        bool: True si se actualizo exitosamente, False si no se encontro
    """
    # Buscamos el producto en el inventario
    producto = buscar_producto(inventario, nombre)
    
    # Si no existe, retornamos False
    if producto is None:
        print(f"Error: Producto '{nombre}' no encontrado")
        return False
    
    # Actualizamos el precio si se proporciono
    if nuevo_precio is not None:
        producto["precio"] = nuevo_precio
        print(f"Precio actualizado a {nuevo_precio:.2f}")
    
    # Actualizamos la cantidad si se proporciono
    if nueva_cantidad is not None:
        producto["cantidad"] = nueva_cantidad
        print(f"Cantidad actualizada a {nueva_cantidad}")
    
    return True

# FUNCION PARA ELIMINAR UN PRODUCTO
def eliminar_producto(inventario, nombre):
    """
    Elimina un producto del inventario
    
    Parametros:
        inventario (list): Lista de diccionarios con los productos
        nombre (str): Nombre del producto a eliminar
    
    Retorna:
        bool: True si se elimino exitosamente, False si no se encontro
    """
    # Buscamos el producto en el inventario
    producto = buscar_producto(inventario, nombre)
    
    # Si no existe, retornamos False
    if producto is None:
        print(f"Error: Producto '{nombre}' no encontrado")
        return False
    
    # Eliminamos el producto de la lista
    inventario.remove(producto)
    print(f"Producto '{nombre}' eliminado")
    return True

# FUNCION PARA CALCULAR ESTADISTICAS
def calcular_estadisticas(inventario):
    """
    Calcula estadisticas del inventario
    
    Parametros:
        inventario (list): Lista de diccionarios con los productos
    
    Retorna:
        dict: Diccionario con todas las estadisticas calculadas
    """
    # Si el inventario esta vacio, retornamos valores en cero
    if len(inventario) == 0:
        return {
            "total_productos": 0,
            "unidades_totales": 0,
            "valor_total": 0,
            "producto_mas_caro": None,
            "producto_mayor_stock": None
        }
    
    # Calculamos el total de unidades sumando todas las cantidades
    unidades_totales = sum(p["cantidad"] for p in inventario)
    
    # Calculamos el valor total del inventario usando lambda
    subtotal = lambda p: p["precio"] * p["cantidad"]
    valor_total = sum(subtotal(p) for p in inventario)
    
    # Encontramos el producto con mayor precio
    producto_mas_caro = max(inventario, key=lambda p: p["precio"])
    
    # Encontramos el producto con mayor cantidad en stock
    producto_mayor_stock = max(inventario, key=lambda p: p["cantidad"])
    
    return {
        "total_productos": len(inventario),
        "unidades_totales": unidades_totales,
        "valor_total": valor_total,
        "producto_mas_caro": (producto_mas_caro["nombre"], producto_mas_caro["precio"]),
        "producto_mayor_stock": (producto_mayor_stock["nombre"], producto_mayor_stock["cantidad"])
    }
