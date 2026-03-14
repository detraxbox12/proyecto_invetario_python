# SISTEMA DE REGISTRO DE INVENTARIO


# se solicita el producto 
nombre = input("Ingrese el nombre del producto: ")

# se solicita el precio del producto y se valida que sea un numero. 
while True:
        try:
            precio = float(input("Ingrese el precio del producto: "))
            break
        except:
            print("Error: Debe ingresar un numero valido para el precio: ")

# se solicita la cantidad del producto y validar que sea un numero entero
while True:
        try:
            cantidad = int(input("Ingresa la cantidad del producto: "))
            break
        except: 
              print("Error: debe ingresar un numero entero para la cantidad")

#calcular el costo total del producto
costo_total = precio * cantidad


# Mostrar resultado en pantalla 
print("\n===== RESULTADO DEL INVENTARIO =====")
print("producto:", nombre )
print("Precio unitario", precio)
print("Cantidad", cantidad)
print("Costo total:", costo_total)


