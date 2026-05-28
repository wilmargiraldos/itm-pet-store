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

