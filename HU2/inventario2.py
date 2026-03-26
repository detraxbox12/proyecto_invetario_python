python
# ==========================================
# SISTEMA DE GESTIÓN DE INVENTARIO PROFESIONAL
# ==========================================

# Estructura global: Una lista que contendrá diccionarios de productos
inventario = []

# --- TASK 5: FUNCIONES MODULARES ---

def agregar_producto():
    #TASK 2: Solicita datos y guarda el producto en un diccionario dentro de la lista.
    nombre = input("Nombre del producto: ")
    
    # Validación de precio
    while True:
        try:
            precio = float(input(f"Ingrese el precio de '{nombre}': "))
            if precio < 0: raise ValueError
            break
        except ValueError:
            print("Error: Ingrese un número positivo para el precio.")

    # Validación de cantidad
    while True:
        try:
            cantidad = int(input(f"Ingrese la cantidad de '{nombre}': "))
            if cantidad < 0: raise ValueError
            break
        except ValueError:
            print("Error: Ingrese un número entero positivo para la cantidad.")

    # Creamos el diccionario y lo añadimos a la lista global
    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    inventario.append(producto)
    print(f"\n'{nombre}' ha sido agregado con éxito.")


def mostrar_inventario():
    #TASK 3: Recorre la lista y muestra los productos formateados.
    print("\n--- INVENTARIO ACTUAL ---")
    if not inventario:
        print("El inventario está vacío actualmente.")
    else:
        for p in inventario:
            # Formato claro pedido en el requerimiento
            print(f"Producto: {p['nombre']} | Precio: {p['precio']:.2f} | Cantidad: {p['cantidad']}")


def calcular_estadisticas():
    #TASK 4: Realiza cálculos matemáticos sobre el inventario.
    if not inventario:
        print("\nNo hay datos para calcular estadísticas.")
        return

    valor_total_inventario = 0
    cantidad_total_items = 0

    for p in inventario:
        # Sumatoria de (precio * cantidad)
        valor_total_inventario += (p['precio'] * p['cantidad'])
        # Conteo de productos registrados
        cantidad_total_items += 1

    print("\n--- ESTADÍSTICAS DEL INVENTARIO ---")
    print(f"Valor total del inventario: ${valor_total_inventario:.2f}")
    print(f"Cantidad de productos diferentes: {cantidad_total_items}")


# --- TASK 1 & 2: MENÚ PRINCIPAL Y BUCLE ---

def menu_principal():
   #Controla el flujo del programa mediante condicionales y un bucle while.
    while True:
        print("\n==============================")
        print("     SISTEMA DE REGISTRO")
        print("==============================")
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Calcular estadísticas")
        print("4. Salir")
        
        opcion = input("Seleccione una opción (1-4): ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_inventario()
        elif opcion == "3":
            calcular_estadisticas()
        elif opcion == "4":
            print("Saliendo del sistema... ¡Hasta pronto!")
            break  # Rompe el bucle para finalizar
        else:
            # Manejo de opciones inválidas
            print(f"'{opcion}' no es una opción válida. Intente de nuevo.")

# Ejecución del programa
if __name__ == "__main__":
    menu_principal()

# OBJETIVO DE LA SEMANA:
# Desarrollar una aplicación funcional en Python aplicando conceptos de:
# Funciones, bucles (while/for), condicionales, manejo de errores y 
# estructuras de datos compuestas (listas de diccionarios).