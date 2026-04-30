# %% [markdown]
# # Resumen Completo de Pandas
# ## (Basado en Clase_4.ipynb y Clase_5.ipynb)
#
# Este documento sirve como una guía interactiva de todas las propiedades, funciones
# y paradigmas de Pandas que se han visto hasta el momento en la materia Análisis de Datos.
# Pandas trabaja sobre la base de NumPy y agrega estructuras diseñadas para manejar
# datos reales (tablas con encabezados, valores nulos, tipos mixtos, etc.).

# %%
import pandas as pd
import csv

# %% [markdown]
# ---
# ## 1. Conceptos Clave: DataFrame y Series
# Pandas tiene dos estructuras de datos fundamentales:
# - **DataFrame**: Una tabla con filas y columnas (como una hoja de Excel). Cada columna tiene un nombre.
# - **Series**: Una sola columna con un índice. Es el "átomo" de un DataFrame.

# %%
# Un DataFrame se puede crear desde una lista de diccionarios
datos = [
    {"Nombre": "Ana",   "Departamento": "Ventas", "Sueldo": 450000},
    {"Nombre": "Juan",  "Departamento": "IT",     "Sueldo": 890000},
    {"Nombre": "Pedro", "Departamento": "IT",     "Sueldo": 750000},
]
df = pd.DataFrame(datos)

# Una Series es simplemente una columna del DataFrame
serie_ejemplo = df["Sueldo"]   # Devuelve un objeto pd.Series
print(type(serie_ejemplo))     # <class 'pandas.core.series.Series'>

# %% [markdown]
# ---
# ## 2. Carga de Datos: pd.read_csv()
# La función estrella de Pandas. Lee un archivo CSV y lo convierte directamente
# en un DataFrame listo para usar. Reemplaza las 15+ líneas que hacía falta
# escribir con el módulo `csv` nativo de Python.

# %%
# Cargamos el archivo de empleados generado en clase
df_empleados = pd.read_csv('empleados.csv')

# En Jupyter/Colab se usa display() para ver la tabla con formato HTML bonito
# En una terminal, print() también funciona.
display(df_empleados)

# %% [markdown]
# ---
# ## 3. Inspección Inicial: head() y tail()
# Las primeras herramientas que usa un analista al recibir un dataset nuevo.
# Por defecto muestran 5 filas, pero se puede pasar un número personalizado.

# %%
# Muestra las primeras N filas (default: 5)
display(df_empleados.head(3))   # Las primeras 3 filas

# Muestra las últimas N filas (default: 5)
display(df_empleados.tail(2))   # Las últimas 2 filas

# %% [markdown]
# ---
# ## 4. Auditoría Técnica: df.info()
# Muestra el "carnet de identidad" del DataFrame:
# - Cuántas filas tiene (RangeIndex)
# - El nombre de cada columna
# - Cuántos valores NO nulos tiene cada columna (Non-Null Count) → detecta datos faltantes
# - El tipo de dato de cada columna (Dtype): int64, float64, object (texto), etc.

# %%
df_empleados.info()
# Ejemplo de salida:
# RangeIndex: 6 entries, 0 to 5
# Data columns (total 5 columns):
#  #   Column        Non-Null Count  Dtype
# ---  ------        --------------  -----
#  0   ID            6 non-null      int64
#  1   Nombre        6 non-null      object
#  2   Departamento  6 non-null      object
#  3   Sueldo        6 non-null      int64
#  4   Edad          6 non-null      int64

# %% [markdown]
# ---
# ## 5. Auditoría Estadística: df.describe()
# Calcula automáticamente las estadísticas descriptivas de TODAS las columnas numéricas:
# count (cantidad), mean (promedio), std (desvío estándar), min, 25%, 50% (mediana), 75% y max.
# Es el equivalente a hacer np.mean(), np.std(), np.min(), etc. de una sola vez.

# %%
display(df_empleados.describe())
# IMPORTANTE: Solo incluye columnas numéricas (int64, float64).
# Las columnas de texto (object) como "Nombre" o "Departamento" son ignoradas.

# %% [markdown]
# ---
# ## 6. Extracción de Columnas: El impacto de los Corchetes
# Dependiendo de cuántos pares de corchetes uses, obtenés un tipo de dato diferente.
# ¡Este es uno de los errores más comunes para principiantes!

# %%
# --- CASO 1: Un corchete → Devuelve una Series ---
# La Serie se muestra como texto plano (sin tabla HTML bonita en Jupyter)
columna_serie = df_empleados['Sueldo']
print("Tipo técnico:", type(columna_serie))  # <class 'pandas.core.series.Series'>
display(columna_serie.head(3))

# --- CASO 2: Doble corchete → Devuelve un DataFrame ---
# El doble corchete convierte el nombre de columna en una lista de una sola columna.
# Conserva el formato de tabla completo.
columna_df = df_empleados[['Sueldo']]
print("Tipo técnico:", type(columna_df))     # <class 'pandas.core.frame.DataFrame'>
display(columna_df.head(3))

# --- CASO 3: Lista de columnas → Siempre devuelve DataFrame ---
# Para seleccionar varias columnas, pasamos una lista Python dentro de los corchetes
columnas_clave = df_empleados[['Nombre', 'Departamento', 'Sueldo']]
print("Tipo técnico:", type(columnas_clave)) # <class 'pandas.core.frame.DataFrame'>
display(columnas_clave.head(4))

# %% [markdown]
# ---
# ## 7. Operaciones Matemáticas sobre una Series
# Al hablar con NumPy, se mencionó que Pandas aprovecha su motor.
# Las funciones matemáticas que se ven aquí son muy similares a las de NumPy,
# pero se llaman como MÉTODOS del objeto Series (con punto), no como funciones sueltas.

# %%
serie_sueldos = df_empleados['Sueldo']

# Suma total de todos los valores de la columna
gasto_total = serie_sueldos.sum()

# Valor máximo y mínimo
sueldo_maximo = serie_sueldos.max()
sueldo_minimo = serie_sueldos.min()

# Promedio
sueldo_promedio = serie_sueldos.mean()

print("Gasto total en salarios: $", gasto_total)
print("Sueldo máximo: $", sueldo_maximo)
print("Sueldo mínimo: $", sueldo_minimo)
print("Sueldo promedio: $", sueldo_promedio)

# %% [markdown]
# ---
# ## 8. Índice Personalizado: set_index()
# Por defecto, Pandas asigna un índice numérico automático (0, 1, 2…).
# Con set_index() le decimos que use una columna con significado real (p.ej. un Legajo o ID).
# Esto hace que loc trabaje de forma más intuitiva porque las filas tienen "nombre".

# %%
import pandas as pd

datos_alumnos = {
    'Legajo': ['TUP-101', 'TUP-102', 'TUP-103', 'TUP-104', 'TUP-105'],
    'Nombre': ['Ana', 'Juan', 'Pedro', 'Laura', 'Sofia'],
    'Programacion_1': [8, 4, 9, 7, 2],
    'Bases_Datos':    [9, 5, 10, 6, 4]
}

df_notas = pd.DataFrame(datos_alumnos)

# Convertimos 'Legajo' en el índice real de las filas
df_notas = df_notas.set_index('Legajo')

print('--- BOLETÍN CON ÍNDICE DE LEGAJO ---')
display(df_notas)

# %% [markdown]
# ---
# ## 9. Navegación Numérica: iloc
# `iloc` = **I**nteger **Loc**ation → navega por POSICIÓN (0, 1, 2…), ignorando los nombres.
# Sintaxis: df.iloc[fila, columna]     (dos puntos `:` = "todo")
# CUIDADO: nunca cambies el orden de las filas sin recordar que iloc cambia de sentido.

# %%
print('--- EXTRACCIÓN CON ILOC ---')

# Todos los datos de la primera fila (Ana) → fila 0, todas las columnas
primera_fila = df_notas.iloc[0, :]
print('Datos de Ana (fila 0):\n', primera_fila)

# Nota puntual: Pedro (fila 2) en Bases de Datos (columna 1)
nota_pedro_bd = df_notas.iloc[2, 1]
print('\nNota de Pedro en BD (iloc[2,1]):', nota_pedro_bd)

# %% [markdown]
# ---
# ## 10. Navegación por Etiquetas: loc
# `loc` = **L**abel **Oc**currence → usa los NOMBRES reales de las filas y columnas.
# Es la herramienta preferida del analista porque no depende del orden físico.
# También permite MODIFICAR valores asignando directamente con `=`.

# %%
print('--- EXTRACCIÓN CON LOC (lectura) ---')

# Boletín completo de Laura por su legajo
boletin_laura = df_notas.loc['TUP-104', :]
print('Boletín de Laura:\n', boletin_laura)

# Submatriz: Juan y Pedro, sólo en Programación 1
notas_especificas = df_notas.loc[['TUP-102', 'TUP-103'], ['Nombre', 'Programacion_1']]
print('\nNotas específicas:')
display(notas_especificas)

# %%
print('--- MODIFICACIÓN CON LOC (escritura) ---')

# Sofía rindió el recuperatorio y se sacó un 7 → actualizamos la base
df_notas.loc['TUP-105', 'Programacion_1'] = 7

print('Boletín actualizado (Sofía ahora tiene 7):')
display(df_notas)

# %% [markdown]
# ---
# ## 11. Filtrado con Máscaras Booleanas
# Una máscara es una Serie de True/False que se usa para filtrar filas.
# Para combinar condiciones:
#   - `&`  → AND (ambas condiciones deben ser True)
#   - `|`  → OR  (al menos una debe ser True)
# IMPORTANTE: cada condición debe ir entre **paréntesis** para evitar errores de precedencia.

# %%
df_ventas_ejemplo = pd.DataFrame({
    'Producto':  ['Notebook', 'Monitor', 'Notebook', 'Teclado', 'Notebook'],
    'Cantidad':  [3, 1, 5, 2, 1],
    'Precio':    [1200.0, 300.0, 1200.0, 50.0, 1200.0]
})

# Máscara: Notebooks compradas en cantidad mayor a 1 (mayorista)
mascara = (df_ventas_ejemplo['Producto'] == 'Notebook') & (df_ventas_ejemplo['Cantidad'] > 1)

df_mayorista = df_ventas_ejemplo[mascara]
print('Ventas mayoristas de Notebooks:')
display(df_mayorista)

print('Total de registros que cumplen el filtro:', len(df_mayorista))

# %% [markdown]
# ---
# ## 12. Vectorización: Operar Columnas Enteras
# Pandas hereda de NumPy la capacidad de operar columnas enteras como si fueran
# números simples. No se necesitan bucles `for`. Esto se llama **vectorización**.

# %%
# Calculamos el monto de cada venta multiplicando columnas completas
df_mayorista = df_mayorista.copy()   # evitamos el SettingWithCopyWarning
df_mayorista['Monto_Venta'] = df_mayorista['Cantidad'] * df_mayorista['Precio']

print('DataFrame con columna calculada (Monto_Venta):')
display(df_mayorista)

# Sumamos todos los montos para obtener la facturación total
facturacion_total = df_mayorista['Monto_Venta'].sum()
print(f'\nFacturación total segmento mayorista Notebooks: ${facturacion_total:,.2f}')

# %% [markdown]
# ---
# ## TABLA RESUMEN RÁPIDA
#
# | Herramienta                          | Qué hace                                                                        |
# |--------------------------------------|---------------------------------------------------------------------------------|
# | pd.read_csv('...')                   | Lee un archivo CSV y lo devuelve como DataFrame                                 |
# | df.head(N)                           | Muestra las primeras N filas (default: 5)                                       |
# | df.tail(N)                           | Muestra las últimas N filas (default: 5)                                        |
# | df.info()                            | Tipos de datos, cantidad de filas, y detección de valores nulos                 |
# | df.describe()                        | Estadísticas descriptivas de todas las columnas numéricas                       |
# | df['columna']                        | Extrae una columna como Series (texto plano en Jupyter)                         |
# | df[['columna']]                      | Extrae una columna como DataFrame (conserva tabla HTML)                         |
# | df[['col1','col2']]                  | Extrae múltiples columnas como DataFrame                                        |
# | serie.sum()                          | Suma todos los valores de la Serie                                              |
# | serie.max()                          | Valor máximo de la Serie                                                        |
# | serie.min()                          | Valor mínimo de la Serie                                                        |
# | serie.mean()                         | Promedio de todos los valores de la Serie                                       |
# | df.set_index('col')                  | Convierte una columna en el índice real de las filas                            |
# | df.iloc[fila, col]                   | Accede a una celda/rango por POSICIÓN numérica (0-based)                        |
# | df.iloc[fila, :]                     | Extrae toda una fila por posición                                               |
# | df.loc['etiq', 'col']                | Accede a una celda/rango por ETIQUETA (nombre real)                             |
# | df.loc['etiq', 'col'] = valor        | Modifica el valor de una celda por etiqueta                                     |
# | df[(cond1) & (cond2)]                | Filtra filas usando máscara booleana AND                                        |
# | df[(cond1) \| (cond2)]               | Filtra filas usando máscara booleana OR                                         |
# | df['nueva'] = df['a'] * df['b']      | Vectorización: crea columna calculada sin usar bucles                           |
