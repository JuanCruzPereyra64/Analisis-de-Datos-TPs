import numpy as np

# Ejercicio 1: Introducción a NumPy y Arrays
print("--- Ejercicio 1 ---")
# 1. Crea una lista de Python con las edades: 22, 25, 30, 35, 40.
edades = [22, 25, 30, 35, 40]

# 2. Convierte esa lista en un array de NumPy.
array_edades = np.array(edades)

# 3. Imprime la dimensión del array utilizando el atributo .ndim.
print(f"La dimension del array es: {array_edades.ndim}")

# 4. Imprime la forma del array utilizando el atributo .shape.
print(f"La forma del array es: {array_edades.shape}")

# 5. Imprime el tipo de dato inicial utilizando el atributo .dtype.
print(f"El tipo de dato inicial es: {array_edades.dtype}")

# 6. Convierte el array a tipo float64 utilizando .astype() y guárdalo en una nueva variable.
array_edades_float = array_edades.astype(np.float64)

# 7. Imprime el nuevo tipo de dato y el array.
print(f"Ahora los elementos del array son del tipo: {array_edades_float.dtype}")
print("Array convertido a float:\n", array_edades_float)

# Ejercicio 2: Secuencias Automáticas
print("\n--- Ejercicio 2 ---")
# 1. Crea un array llamado ids_clientes que contenga todos los números enteros del 1 al 100 utilizando la función np.arange().
ids_clientes = np.arange(1, 101)
print("IDs de clientes:\n", ids_clientes)

# 2. Crea un array llamado puntos_grafico que contenga exactamente 50 números espaciados uniformemente entre el 0 y el 10, utilizando la función np.linspace().
puntos_grafico = np.linspace(0, 10, 50)
print("Puntos para gráfico:\n", puntos_grafico)

# Ejercicio 3: Matrices y Datos Aleatorios
print("\n--- Ejercicio 3 ---")
# 1. Crea una matriz (array de 2 dimensiones) de 3 filas por 4 columnas llena completamente de números aleatorios utilizando np.random.rand().
matriz_aleatoria = np.random.rand(3, 4)
print("Matriz aleatoria:\n", matriz_aleatoria)

# 2. Crea una matriz del mismo tamaño (3x4) pero que contenga únicamente el número 1, utilizando np.ones().
matriz_unos = np.ones((3, 4))
print("Matriz de unos:\n", matriz_unos)

# Ejercicio 4: El Simulador de Inventario (Integración)
print("\n--- Ejercicio 4 ---")
# 1. Pídele al usuario que ingrese la cantidad de "Sucursales" y la cantidad de "Productos" utilizando input().
# 2. Transforma esos ingresos en números enteros.
sucursales_str = input("Ingrese la cantidad de Sucursales: ")
productos_str = input("Ingrese la cantidad de Productos: ")

sucursales = int(sucursales_str)
productos = int(productos_str)

# 3. Utilizando NumPy, genera una matriz de ceros (np.zeros) donde las filas representen las sucursales y las columnas los productos.
inventario = np.zeros((sucursales, productos))

# 4. Imprime la matriz resultante con un mensaje que diga: "Base de datos de inventario inicializada correctamente".
print("Base de datos de inventario inicializada correctamente:")
print(inventario)

# Ejercicio 5: Redimensionando la realidad (Reshape)
print("\n--- Ejercicio 5 ---")
# 1. Crea un array de 12 números consecutivos utilizando la función np.arange(1, 13).
vector_12 = np.arange(1, 13)

# 2. Utiliza el método .reshape() para transformar ese vector de 1 dimensión (1D) en una matriz bidimensional (2D) de 3 filas y 4 columnas.
matriz_3x4 = vector_12.reshape(3, 4)

# 3. Imprime la matriz resultante y verifica sus nuevas dimensiones con el atributo .ndim.
print("Matriz de 3x4:\n", matriz_3x4)
print(f"Dimensiones de la nueva matriz: {matriz_3x4.ndim}")

# Ejercicio 6: El peso de los datos (Optimización)
print("\n--- Ejercicio 6 ---")
# 1. Crea un array que simule 5 temperaturas exactas: [25.5, 28.1, 22.4, 19.9, 30.2]. Verifica imprimiendo su .dtype que por defecto es float64.
temperaturas = np.array([25.5, 28.1, 22.4, 19.9, 30.2])
print(f"Temperaturas: {temperaturas}")
print(f"Tipo de dato inicial: {temperaturas.dtype}")

# 2. Supongamos que para este análisis no nos importan los decimales y queremos ahorrar memoria. Convierte el array a números enteros (int32) utilizando la función .astype() y guárdalo en una nueva variable.
temperaturas_int = temperaturas.astype(np.int32)

# 3. Imprime el nuevo array. (Observa cómo NumPy corta directamente los decimales para transformarlo en entero).
print(f"Temperaturas enteras: {temperaturas_int}")
print(f"Nuevo tipo de dato: {temperaturas_int.dtype}")

# Ejercicio 7: Simulador de Dados (Números Aleatorios Enteros)
print("\n--- Ejercicio 7 ---")
# 1. Investiga en la documentación oficial y utiliza la función np.random.randint() para generar un array con 10 números enteros aleatorios entre el 1 y el 6.
tiradas_dado = np.random.randint(1, 7, size=10)

# 2. Imprime el array con las tiradas generadas.
print("Tiradas del dado: ", tiradas_dado)

# Ejercicio 8: Limpieza de sensores (Conversión desde texto)
print("\n--- Ejercicio 8 ---")
# 1. Crea un array de NumPy a partir de esa lista de textos.
humedad_texto = ["45.2", "48.1", "42.5", "50.0"]
array_humedad_texto = np.array(humedad_texto)

# 2. Si intentas hacer una suma matemática de todos los elementos ahora mismo, vas a notar que los textos se pegan entre sí en lugar de sumarse matemáticamente.
# Solución 3. Convierte el array al tipo de dato float64 con .astype() e imprime el array ya limpio y listo para operar.
array_humedad = array_humedad_texto.astype(np.float64)
print("Array de humedad limpio:", array_humedad)
print("Suma matemática de la humedad:", np.sum(array_humedad))

# Ejercicio 9: La Matriz Identidad y un pequeño "spoiler"
print("\n--- Ejercicio 9 ---")
# 1. Investiga la función np.eye() y úsala para crear una "matriz identidad" de 4x4.
matriz_identidad = np.eye(4)

# 2. Guarda esa matriz en una variable e imprímela.
print("Matriz identidad de 4x4:\n", matriz_identidad)

# 3. Ahora, la magia de NumPy: toma esa variable, multiplícala por el número 5 e imprime el resultado.
resultado_multiplicacion = matriz_identidad * 5
print("Matriz multiplicada por 5:\n", resultado_multiplicacion)
