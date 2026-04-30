import numpy as np

a = np.array([1,2],[3,4],[5,8]) #Creacion de un array

b = np.array([[1,2,3], [4,5,6]]) #Desde una lista de listas (matriz)

c = np.zeros((3,4)) #Matriz de ceros de 3x4

d= np.ones((3,4)) #Matriz de unos de 3x4

e = np.linespace(1,3,6) #Matriz que guarda 6 numeros del 1 al 3

f= np.arange(0,10.2) #Matriz que guarda numeros del 1 al 10 de 2 en 2

#Indexacion de datos

# Para acceder a los elementos de un array de 1D
# v[0] primer elemento v[-1] ultimo elemento
#Para acceder a arrays de 2D
# v[3,4] elemento en la columna 3 fila 4

# slicing => Recordadr que nunca agarra el final que se le coloca

# array[inicio:fin:paso]
# matriz[fila:fila, :] Todas las columnas
# matriz [:, 0:2] Todas las filas

# Vectorizacion => Resuelve todo en una linea de codigo

sueldos = np.array([50000, 60000, 70000])

resultado = sueldos + 10000 # ACA

# Broadcasting 

# Mecanismo por el cual numpy opera sobre arrays de forma distinta sin copiar datos en memoria

m = np.array([1,2,3], [4,5,6])
v = np.array [10,20,30]
# m + v => Se aplica a todas las filas

# Existe una funcion que se utiliza para cambiar el tipo de dato

array_flotante = sueldos.astype("float64")

# Transforma el tipo de datos del array sueldos en un array nuevo, siepre uno nuevo

# La libreria time se utiliza como un temporizador y se inicia con time.time()
# y se finaliza con time.time() 
# Arroja la hora de inicio el primero y la horaa de finalizacion el segundo


