# MODULO DE ARCHIVOS - FUNCIONES PARA PERSISTENCIA DE DATOS
# Este modulo maneja la lectura y escritura de archivos CSV
# para guardar y cargar el inventario

import csv

# FUNCION PARA GUARDAR EL INVENTARIO EN CSV
def guardar_csv(inventario, ruta, incluir_header=True):
    """
    Guarda el inventario en un archivo CSV
    
    Parametros:
        inventario (list): Lista de diccionarios con los productos
        ruta (str): Ruta donde guardar el archivo
        incluir_header (bool): Si incluir encabezado en el archivo
    
    Retorna:
        bool: True si se guardo exitosamente, False si hubo error
    """
    # Validamos que el inventario no este vacio
    if len(inventario) == 0:
        print("Error: El inventario esta vacio. No hay nada que guardar.")
        return False
    
    try:
        # Abrimos el archivo para escritura
        with open(ruta, 'w', newline='', encoding='utf-8') as archivo:
            escritor = csv.writer(archivo)
            
            # Escribimos el encabezado si se solicita
            if incluir_header:
                escritor.writerow(['nombre', 'precio', 'cantidad'])
            
            # Escribimos cada producto
            for producto in inventario:
                escritor.writerow([
                    producto['nombre'],
                    producto['precio'],
                    producto['cantidad']
                ])
        
        print(f"Inventario guardado en: {ruta}")
        return True
        
    except PermissionError:
        print(f"Error: No tienes permisos para escribir en '{ruta}'")
        return False
    except Exception as e:
        print(f"Error al guardar el archivo: {e}")
        return False

# FUNCION PARA CARGAR EL INVENTARIO DESDE CSV
def cargar_csv(ruta):
    """
    Carga productos desde un archivo CSV
    
    Parametros:
        ruta (str): Ruta del archivo a cargar
    
    Retorna:
        tuple: (lista de productos, numero de filas invalidas)
            o (None, 0) si hay error
    """
    productos_cargados = []
    filas_invalidas = 0
    
    try:
        # Abrimos el archivo CSV para lectura
        with open(ruta, 'r', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)
            
            # Leemos la primera fila (encabezado)
            try:
                encabezado = next(lector)
            except StopIteration:
                print("Error: El archivo esta vacio")
                return None, 0
            
            # Validamos que el encabezado sea correcto
            if encabezado != ['nombre', 'precio', 'cantidad']:
                print("Error: Formato de archivo invalido")
                print(f"Se esperaba: nombre,precio,cantidad")
                print(f"Se encontro: {','.join(encabezado)}")
                return None, 0
            
            # Leemos cada fila del archivo
            numero_linea = 2
            for fila in lector:
                # Validamos que la fila tenga exactamente 3 columnas
                if len(fila) != 3:
                    filas_invalidas += 1
                    numero_linea += 1
                    continue
                
                try:
                    # Extraemos los datos de la fila
                    nombre = fila[0].strip()
                    precio = float(fila[1])
                    cantidad = int(fila[2])
                    
                    # Validamos que precio y cantidad no sean negativos
                    if precio < 0 or cantidad < 0:
                        filas_invalidas += 1
                        numero_linea += 1
                        continue
                    
                    # Validamos que el nombre tenga contenido
                    if not nombre:
                        filas_invalidas += 1
                        numero_linea += 1
                        continue
                    
                    # Creamos el diccionario del producto
                    producto = {
                        "nombre": nombre,
                        "precio": precio,
                        "cantidad": cantidad
                    }
                    
                    # Agregamos el producto a la lista
                    productos_cargados.append(producto)
                    
                except ValueError:
                    # Si hay error de conversion, la fila es invalida
                    filas_invalidas += 1
                
                numero_linea += 1
        
        # Retornamos los productos cargados y el contador de errores
        return productos_cargados, filas_invalidas
        
    except FileNotFoundError:
        print(f"Error: El archivo '{ruta}' no existe")
        return None, 0
    except UnicodeDecodeError:
        print("Error: El archivo no se puede leer. Formato de texto invalido")
        return None, 0
    except Exception as e:
        print(f"Error al cargar el archivo: {e}")
        return None, 0

# FUNCION PARA FUSIONAR INVENTARIOS
def fusionar_inventarios(inventario_actual, inventario_nuevo):
    """
    Fusiona dos inventarios
    Si un producto ya existe, suma la cantidad y actualiza el precio
    
    Parametros:
        inventario_actual (list): Inventario existente
        inventario_nuevo (list): Inventario a fusionar
    
    Retorna:
        tuple: (productos_agregados, productos_actualizados)
    """
    # Contadores para productos agregados y actualizados
    productos_agregados = 0
    productos_actualizados = 0
    
    # Recorremos cada producto del inventario nuevo
    for producto_nuevo in inventario_nuevo:
        encontrado = False
        
        # Buscamos si el producto ya existe en el inventario actual
        for producto_actual in inventario_actual:
            if producto_actual["nombre"].lower() == producto_nuevo["nombre"].lower():
                # Si existe: sumamos cantidad y actualizamos precio
                producto_actual["cantidad"] += producto_nuevo["cantidad"]
                producto_actual["precio"] = producto_nuevo["precio"]
                productos_actualizados += 1
                encontrado = True
                break
        
        # Si el producto no existe, lo agregamos al inventario
        if not encontrado:
            inventario_actual.append(producto_nuevo)
            productos_agregados += 1
    
    # Retornamos los contadores
    return productos_agregados, productos_actualizados
