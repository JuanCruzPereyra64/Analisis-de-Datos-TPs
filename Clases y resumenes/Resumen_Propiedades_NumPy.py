# %% [markdown]
# # Resumen Completo de NumPy
# ## (Basado en Apuntes Teóricos, PDFs y Clases Prácticas)
#
# Este documento sirve como una guía interactiva de todas las propiedades, funciones 
# y paradigmas de NumPy que se han visto hasta el momento en la materia Análisis de Datos.

# %%
import numpy as np

# %% [markdown]
# ---
# ## 1. Creación de Arrays y Matrices
# Las formas fundamentales de instanciar arreglos en NumPy.

# %%
# A partir de listas tradicionales
vector = np.array([10, 20, 30])
matriz = np.array([[1, 2, 3], [4, 5, 6]])

# Secuencias numéricas
rango = np.arange(1, 13)               # Números del 1 al 12 consecutivos (análogo a range)
rango_espaciado = np.arange(0, 10, 2)  # Del 0 al 10, de a 2 pasos
puntos = np.linspace(0, 10, 50)        # 50 números espaciados uniformemente entre 0 y 10

# Matrices especiales predefinidas
matriz_ceros = np.zeros((3, 4))        # Matriz de 3 filas x 4 columnas llena de ceros
matriz_unos = np.ones((3, 4))          # Matriz de 3x4 llena de unos
matriz_identidad = np.eye(4)           # Matriz identidad de 4x4 (1s en la diagonal principal)

# Generación aleatoria
aleatorios = np.random.rand(3, 4)      # Matriz 3x4 con valores aleatorios entre 0 y 1
dados = np.random.randint(1, 7, size=10) # 10 números enteros aleatorios entre 1 y 6

# %% [markdown]
# ---
# ## 2. Conversión de Tipos de Datos (Casting)
# NumPy permite cambiar el tipo de los elementos de un array con `astype()`.

# %%
edades_texto = np.array(['25', '30', '45'])
# Convertimos de string a entero de 32 bits y luego a float de 64 bits
edades_int = edades_texto.astype(np.int32)
edades_float = edades_int.astype(np.float64)

# %% [markdown]
# ---
# ## 3. Indexing y Slicing (El arte de recortar)
# El acceso a los datos abandona la doble sintaxis `lista[0][1]` y adopta la notación:
# `array[filas_inicio:filas_fin, col_inicio:col_fin]`

# %%
matriz_ejemplo = np.arange(1, 17).reshape(4, 4)
print("Matriz Original:\n", matriz_ejemplo)

# Acceso Exacto
elemento = matriz_ejemplo[2, 3] # Fila 2, Columna 3 (Índices arrancan en 0)

# Slicing por rango
primeras_3_filas = matriz_ejemplo[0:3, :]  # El ':' solo significa "tráeme todo" en las columnas

# Índices negativos
ultima_fila = matriz_ejemplo[-1, :] # Va de atrás hacia adelante

# %% [markdown]
# ---
# ## 4. Paradigma Vectorial y Broadcasting
# NumPy abandona el bucle `for` delegando las operaciones elemento a elemento a nivel C.

# %%
# Vectorización Clásica
sueldos = np.array([1000, 2000, 3000])
sueldos_actualizados = sueldos * 1.5 # Se aplica la multiplicación a toda la matriz a la vez

# Broadcasting (Magia matemática)
# NumPy "estira" conceptualmente los arrays de diferentes tamaños para hacer operaciones,
# sin gastar memoria RAM extra copiando elementos.
array_a = np.array([[10, 20, 30], [40, 50, 60]])
escalar = 5
resultado = array_a + escalar  # Suma 5 a cada celda instantáneamente

# %% [markdown]
# ---
# ## 5. Funciones Estadísticas y Ejes (Axis)
# Operaciones descriptivas ultrarrápidas, vitales para buscar anomalías.

# %%
notas_curso = np.array([[7, 8, 9], [4, 5, 2], [10, 10, 10]])

promedio_total = np.mean(notas_curso)  # Promedio de todos los elementos
suma_total = np.sum(notas_curso)       # Suma masiva
valor_maximo = np.max(notas_curso)
valor_minimo = np.min(notas_curso)

# Desviación Estándar (np.std): Qué tan dispersos están los datos con respecto al promedio
dispersion = np.std(notas_curso)

# El control de los Ejes (Axis)
# axis=0 -> Colapsa filas (La operación cae verticalmente, da un resultado por columna)
promedio_por_materia = np.mean(notas_curso, axis=0)

# axis=1 -> Colapsa columnas (La operación barre horizontalmente, da un resultado por fila)
promedio_por_alumno = np.mean(notas_curso, axis=1)

# %% [markdown]
# ---
# ## 6. Máscaras Booleanas y Operadores Bitwise
# Filtros de alto rendimiento que evalúan una condición en toda la matriz a la vez.

# %%
salarios = np.array([500, 1200, 900, 3000, 2500])
departamentos = np.array(["Ventas", "IT", "HR", "IT", "IT"])

# 1. La Pregunta (Genera el mapa de booleanos True/False)
mascara_altos = salarios > 1000

# 2. La Aplicación (Filtra y devuelve solo los True)
salarios_altos = salarios[mascara_altos]

# Choque de operadores: and vs & | or vs | | not vs ~
# ¡En NumPy "and", "or" y "not" de Python nativo dan ValueError!
# Deben usarse operadores bitwise (a nivel de bits) y siempre ir entre paréntesis ()
mascara_it_altos = (salarios > 1000) & (departamentos == "IT")
mascara_it_o_altos = (salarios > 1000) | (departamentos == "IT")
it_altos_filtrados = salarios[mascara_it_altos]

# %% [markdown]
# ---
# ## 7. Modificación Condicional: np.where()
# El equivalente mágico de un bloque `if-else` iterativo de Python.
# Sintaxis: np.where(condición, valor_si_cumple, valor_si_no_cumple)

# %%
calificaciones = np.array([4, 8, 5, 10, 2])

# Evaluación múltiple simultánea para cambiar valores
estados = np.where(calificaciones >= 6, "Aprobado", "Desaprobado")
print("Estados:", estados)

# Las máscaras también se pueden usar directamente para modificar valores (limpieza de datos)
# Si quiero que toda calificación < 4 sea un 4 ("aprobación por presentación")
calificaciones[calificaciones < 4] = 4
print("Calificaciones niveladas:", calificaciones)
