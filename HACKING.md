# NOTAS TÉCNICAS

## Paso 2:

En este paso se declaran tres variables numéricas (enteros), que servirán para almacenar la cantidad disponbible de mascotas, diferenciando cada cantidad por tipo de mascota, inferible a partir del nombre.

## Paso 3:

En este paso se declaran una variable de tipo acumulador / sumador, contabiliza la cantidad total de mascotas disponibles.

## Paso 4:

En este paso se hace uso de la función `input()` de Python para obtener datos desde la entrada (el nombre del usuario).

## Paso 5:

En este paso se hace uso del concepto "CONCATENAR", en Python existen muchas formas de concatener variables, en el caso puntual de cadenas:

   - Se puede usar el operador de suma "+", este operador devuelve un nuevo string con el contenido concatenado:

   ```{python}
   a = "Hola"
   b = "Mundo"
   c = a + b
   ```

   La salida esperada es "HolaMundo", para agregar un espacio intermedio, simplemente se hace de forma explícita:

   ```{python}
   a = "Hola"
   b = "Mundo"
   c = a + " " + b
   ```

   La salida esperada es "Hola Mundo"

   - Se recomienda usar f-strings, que es la forma recomendada para Python (3.6+):

   ```{python}
   a = "Hola"
   b = "Mundo"
   c = f"{a} {b}"
   ```

   La salida esperada es "Hola Mundo"

   Adicional a esto, Python cuenta con muchas formas adicionales de realizar la concatenación, cada una con sus ventajas y desventajas.

## Paso 6:

Nada importante que comentar en este paso

## Paso 7:

Se crea una nueva variable tipo "Lista", que almacenará las compras (Compras)

🟩 1. Listas (list)

**Definición**

Una lista es una secuencia ordenada, mutable y heterogénea de elementos.
Es el contenedor más usado en Python.

**Propiedades clave**

* Ordenada: mantiene el orden de inserción.
* Mutable: puedes modificar, agregar o eliminar elementos.
* Indexable: soporta índices positivos y negativos.
* Heterogénea: puede contener cualquier tipo de objeto.
* Dinámica: crece y se reduce automáticamente.

Sintaxis
```{python}
lista = [1, "hola", 3.14, True]
```

🟦 2. Tuplas (tuple)

**Definición**

Una tupla es una secuencia ordenada, inmutable y heterogénea.
Se usa para datos que no deben cambiar.

**Propiedades clave**

* Ordenada
* Inmutable: no se puede modificar después de creada.
* Indexable
* Heterogénea
* Más ligera y rápida que una lista.

Sintaxis
```{python}
tupla = (1, "hola", 3.14)
```

Tupla de un solo elemento:

```{python}
t = (5,)
```

⭐ Resumen comparativo (incluye otras colecciones)

| Tipo | Ordenado | Mutable | Duplicados | Uso típico |
| --- | --- | --- | --- | --- |
| ``list`` | Sí | Sí | Sí | Colecciones generales |
| ``tuple`` | Sí | No | Sí | Datos constantes |
| ``set`` | No | Sí | No | Operaciones matemáticas |
| ``frozenset`` | No | No | No | Clave de diccionario |
| ``dict`` | Sí | Sí | Claves únicas | Mapeos |
| ``range`` | Sí | No | Sí | Secuencias numéricas |
| ``str`` | Sí | No | Sí | Texto |
| ``bytes`` | Sí | No | Sí | Datos binarios |
| ``bytearray`` | Sí | Sí | Sí | Binario mutable |
| ``deque`` | Sí | Sí | Sí | Colas eficientes |