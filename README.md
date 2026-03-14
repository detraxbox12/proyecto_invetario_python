# Sistema de Inventario en Python

![alt text](<Diagrama sin título.drawio.png>)

Este proyecto es un programa desarrollado en Python que permite registrar un producto en un inventario desde la consola. el usuario ingresa el nombre del producto, el precio y la cantidad, y el sistema calcula automáticamente el costo total.

---

## 1. Requisitos

Antes de ejecutar el programa asegúrate de tener instalado:

- Python 3
- Terminal o consola
- Un editor de código (opcional) como Visual Studio Code

Puedes verificar si Python está instalado con:

python --version

o

python3 --version
---

## 2. Descargar el proyecto

Clona el repositorio desde GitHub:

git clone https://github.com/detraxbox12/proyecto_invetario_python.git


Luego entra a la carpeta del proyecto:

cd inventario


## 3. Ejecutar el programa

Para ejecutar el programa usa el siguiente comando:

python inventario.py

o

python3 inventario.py

---

## 4. Funcionamiento del programa

El programa realiza tres pasos principales.

### 4.1 Entrada de datos

El sistema solicita al usuario:

- Nombre del producto
- Precio del producto
- Cantidad del producto

Ejemplo:

```
Ingrese el nombre del producto: Lapiz
Ingrese el precio del producto: 500
Ingrese la cantidad del producto: 3
```

---

### 4.2 Procesamiento

El programa calcula el costo total utilizando la siguiente fórmula:

```
costo_total = precio * cantidad
```

---

### 4.3 Salida de resultados

Después del cálculo el sistema muestra la información en la consola.

Ejemplo:

```
===== RESULTADO DEL INVENTARIO =====

Producto: Lapiz
Precio unitario: 500
Cantidad: 3
Costo total: 1500
```

---

## 5. Estructura del proyecto

```
inventario/
│
├── inventario.py
└── README.md
```

Descripción de archivos:

- inventario.py → contiene el código del programa.
- README.md → contiene la documentación del proyecto.

---

## 6. Conceptos de programación utilizados

En este proyecto se aplican conceptos básicos de Python como:

- Variables
- Entrada de datos con input()
- Conversión de datos con float() e int()
- Validación de datos
- Operaciones matemáticas
- Uso de print() para mostrar resultados

---

## 7. Ejemplo de uso

Ejecutar el programa:

```bash
python inventario.py
```

Ingresar los datos solicitados:

```
Ingrese el nombre del producto: Cuaderno
Ingrese el precio del producto: 2000
Ingrese la cantidad del producto: 4
```

Resultado:

```
Producto: Cuaderno
Precio unitario: 2000
Cantidad: 4
Costo total: 8000
```

---

## 8. Autor

Carlos Cantillo  
Estudiante de programación en RIWI