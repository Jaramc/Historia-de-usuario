# PROGRAMA PRINCIPAL - SISTEMA DE INVENTARIO AVANZADO
# Este es el archivo principal que integra todos los modulos
# y proporciona una interfaz de menu para el usuario

# Importamos los modulos necesarios
from servicios import (
    agregar_producto,
    mostrar_inventario,
    buscar_producto,
    actualizar_producto,
    eliminar_producto,
    calcular_estadisticas
)
from archivos import guardar_csv, cargar_csv, fusionar_inventarios

# INVENTARIO GLOBAL
# Lista que almacena todos los productos en memoria
inventario = []


# BUCLE PRINCIPAL
while True:
    try:
        # Mostramos el menu
        print("\n" + "="*60)
        print(" "*15 + "SISTEMA DE INVENTARIO")
        print("="*60)
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Buscar producto")
        print("4. Actualizar producto")
        print("5. Eliminar producto")
        print("6. Ver estadisticas")
        print("7. Guardar inventario (CSV)")
        print("8. Cargar inventario (CSV)")
        print("9. Salir")
        print("="*60)
        
        opcion = input("\nSeleccione una opcion (1-9): ").strip()
        
        if opcion == '1':
            # OPCION 1: Agregar producto nuevo al inventario
            nombre = input("Nombre del producto: ").strip()
            # Validamos que el nombre no este vacio
            if not nombre:
                print("Error: El nombre no puede estar vacio")
                continue
            
            # Solicitamos y validamos el precio
            try:
                precio = float(input("Precio: "))
                if precio < 0:
                    print("Error: El precio no puede ser negativo")
                    continue
            except ValueError:
                print("Error: El precio debe ser un numero valido")
                continue
            
            # Solicitamos y validamos la cantidad
            try:
                cantidad = int(input("Cantidad: "))
                if cantidad < 0:
                    print("Error: La cantidad no puede ser negativa")
                    continue
            except ValueError:
                print("Error: La cantidad debe ser un numero entero")
                continue
            
            # Agregamos el producto al inventario
            agregar_producto(inventario, nombre, precio, cantidad)
            
        elif opcion == '2':
            # OPCION 2: Mostrar todos los productos del inventario
            mostrar_inventario(inventario)
            
        elif opcion == '3':
            # OPCION 3: Buscar un producto especifico por nombre
            nombre = input("Nombre del producto a buscar: ").strip()
            producto = buscar_producto(inventario, nombre)
            
            # Mostramos el resultado de la busqueda
            if producto:
                print("Producto encontrado:")
                print(f"Nombre: {producto['nombre']}")
                print(f"Precio: {producto['precio']:.2f}")
                print(f"Cantidad: {producto['cantidad']}")
            else:
                print(f"Producto '{nombre}' no encontrado")
                
        elif opcion == '4':
            # OPCION 4: Actualizar precio o cantidad de un producto existente
            nombre = input("Nombre del producto a actualizar: ").strip()
            
            # Verificamos que el producto exista
            producto = buscar_producto(inventario, nombre)
            if not producto:
                print(f"Producto '{nombre}' no encontrado")
                continue
            
            # Mostramos valores actuales
            print(f"Producto: {producto['nombre']}")
            print(f"Precio actual: {producto['precio']:.2f}")
            print(f"Cantidad actual: {producto['cantidad']}")
            print("Deja en blanco para mantener el valor actual")
            
            # Solicitamos nuevo precio (opcional)
            nuevo_precio = None
            precio_input = input("Nuevo precio: ").strip()
            if precio_input:
                try:
                    nuevo_precio = float(precio_input)
                    if nuevo_precio < 0:
                        print("Error: El precio no puede ser negativo")
                        continue
                except ValueError:
                    print("Error: El precio debe ser un numero valido")
                    continue
            
            # Solicitamos nueva cantidad (opcional)
            nueva_cantidad = None
            cantidad_input = input("Nueva cantidad: ").strip()
            if cantidad_input:
                try:
                    nueva_cantidad = int(cantidad_input)
                    if nueva_cantidad < 0:
                        print("Error: La cantidad no puede ser negativa")
                        continue
                except ValueError:
                    print("Error: La cantidad debe ser un numero entero")
                    continue
            
            # Actualizamos el producto con los nuevos valores
            actualizar_producto(inventario, nombre, nuevo_precio, nueva_cantidad)
            
        elif opcion == '5':
            # OPCION 5: Eliminar un producto del inventario
            nombre = input("Nombre del producto a eliminar: ").strip()
            # Solicitamos confirmacion antes de eliminar
            confirmacion = input(f"Estas seguro de eliminar '{nombre}'? (S/N): ").strip().upper()
            
            if confirmacion == 'S':
                eliminar_producto(inventario, nombre)
            else:
                print("Operacion cancelada")
                
        elif opcion == '6':
            # OPCION 6: Calcular y mostrar estadisticas del inventario
            stats = calcular_estadisticas(inventario)
            
            # Verificamos si hay productos en el inventario
            if stats["total_productos"] == 0:
                print("El inventario esta vacio")
            else:
                # Mostramos todas las estadisticas calculadas
                print(f"Total de productos diferentes: {stats['total_productos']}")
                print(f"Unidades totales en stock: {stats['unidades_totales']}")
                print(f"Valor total del inventario: {stats['valor_total']:.2f}")
                print(f"Producto mas caro: {stats['producto_mas_caro'][0]} ({stats['producto_mas_caro'][1]:.2f})")
                print(f"Producto con mayor stock: {stats['producto_mayor_stock'][0]} ({stats['producto_mayor_stock'][1]} unidades)")
                
        elif opcion == '7':
            # OPCION 7: Guardar el inventario en un archivo CSV
            ruta = input("Ruta del archivo: ").strip()
            
            # Si no especifica ruta, usamos nombre por defecto
            if not ruta:
                ruta = "inventario.csv"
            
            # Agregamos extension .csv si no la tiene
            if not ruta.endswith('.csv'):
                ruta += '.csv'
            
            # Guardamos el inventario en el archivo
            guardar_csv(inventario, ruta)
            
        elif opcion == '8':
            # OPCION 8: Cargar productos desde un archivo CSV
            ruta = input("Ruta del archivo a cargar: ").strip()
            
            # Validamos que se haya especificado una ruta
            if not ruta:
                print("Error: Debes especificar una ruta")
                continue
            
            # Cargamos los productos del archivo
            productos_nuevos, filas_invalidas = cargar_csv(ruta)
            
            # Verificamos si hubo error al cargar
            if productos_nuevos is None:
                continue
            
            # Verificamos si el archivo contenia productos validos
            if len(productos_nuevos) == 0:
                print("El archivo no contiene productos validos")
                continue
            
            # Mostramos resultado de la carga
            print(f"Se cargaron {len(productos_nuevos)} productos del archivo")
            if filas_invalidas > 0:
                print(f"{filas_invalidas} filas invalidas omitidas")
            
            # Si ya hay productos, preguntamos que hacer
            if len(inventario) > 0:
                print(f"Actualmente hay {len(inventario)} productos en el inventario")
                opcion_carga = input("Sobrescribir inventario actual? (S/N): ").strip().upper()
                
                if opcion_carga == 'S':
                    # Reemplazamos el inventario completo
                    inventario.clear()
                    inventario.extend(productos_nuevos)
                    print(f"Inventario reemplazado. Total: {len(inventario)} productos")
                else:
                    # Fusionamos ambos inventarios
                    agregados, actualizados = fusionar_inventarios(inventario, productos_nuevos)
                    print(f"Productos nuevos agregados: {agregados}")
                    print(f"Productos actualizados: {actualizados}")
                    print(f"Total de productos en inventario: {len(inventario)}")
            else:
                # Si esta vacio, simplemente cargamos
                inventario.extend(productos_nuevos)
                print(f"Inventario cargado. Total: {len(inventario)} productos")
                
        elif opcion == '9':
            # OPCION 9: Salir del programa
            break
        else:
            # Opcion no valida
            print("Opcion invalida. Seleccione una opcion del 1 al 9")
    
    # Manejo de excepciones
    except KeyboardInterrupt:
        # Si el usuario presiona Ctrl+C
        print("Programa interrumpido")
        break
    except Exception as e:
        # Cualquier otro error
        print(f"Error: {e}")
        print("El programa continuara ejecutandose")
