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

## Paso 8:

🟩 ¿Qué es def en Python?
def es una palabra reservada de Python utilizada para definir funciones.
Es la instrucción que le dice al intérprete:

“A partir de aquí comienza la definición de una función con este nombre, estos parámetros y este bloque de instrucciones”.

En otras palabras:

✔ def sirve para crear funciones
Funciones que luego puedes llamar, reutilizar, parametrizar y documentar.

🟦 ¿Qué hace exactamente def?

Cuando Python encuentra una línea que empieza con def:

1. Registra el nombre de la función en el espacio de nombres actual.
2. Crea un objeto función con el bloque indentado que sigue.
3. Asocia los parámetros definidos entre paréntesis.
4. Opcionalmente guarda un docstring si está presente.
5. No ejecuta el cuerpo de la función en ese momento; solo la define.
6. La función queda lista para ser llamada más adelante.

🟨 Sintaxis general
```{python}
def nombre_funcion(parámetros):
    """Docstring opcional que describe la función."""
    instrucciones
    return valor_opcional
```

En este paso, se define una nueva función que mostrará el menú principal de la aplicación, las condiciones de diseño que pesaron fueron estas:

- Separación de responsabilidades: la clase queda enfocada en el flujo principal de la aplicación, mientras que mostrar_menu se encarga solo de la interfaz de menú.
- Menor acoplamiento: al no vivir dentro de la clase, la función no queda atada a atributos como nombre, apellido o compras.
- Más facilidad para crecer: si después el menú se reutiliza o se cambia, no obliga a modificar la clase principal.
- Más simple de probar y leer: una función independiente es más fácil de ubicar y mantener cuando todavía no hay lógica real detrás de cada opción.

## Paso 9:

Se implementa la funcionalidad de mostrar inventario, creando una nueva función para ello.
La opción 1 ya muestra el inventario actual usando num_perros, num_gatos, num_pajaros y animales_totales. Las opciones 2 y 3 siguen como pendientes, y la 4 solo informa salida, sin sumar lógica de negocio todavía.

## Paso 10:

Se implementa la funcionalidad de comprar animal (WIP). Por ahora se limita unicamente a crear una lista vacia llamada "Carrito"

## Paso 11:

Continúa la implementación de la funcionalidad de comprar animal (WIP).

Conceptos utilizados:

- Loops infinitos: Hace uso de un bucle while para solicitar al usuario que elija un animal para comprar. (Solo podrá incluir uno por especie).
- Lectura y validación de entrada de usuario: Ingresar 'F', finaliza la ejecución de esta funcionalidad (rompe el bucle). Ingresar 'V', visualiza el contenido actual del carrito de compras.
- Uso de break y continue

🟩 break — salir del bucle inmediatamente

✔ ¿Qué hace?

**break** detiene por completo la ejecución del bucle en el que se encuentra.
No importa si la condición del while sigue siendo verdadera o si el for tiene más elementos: el bucle termina en ese instante.

✔ ¿Para qué sirve?

- Para salir temprano cuando ya encontraste lo que buscabas.
- Para evitar trabajo innecesario.
- Para manejar condiciones excepcionales dentro de un bucle.
- Para controlar bucles while True (muy común en menús e interacción con el usuario).

✔ Ejemplo simple

```{python}
i = 1
while i <= 10:
    if i == 5:
        break   # Salimos del bucle cuando i es 5
    print(i)
    i += 1
```

Salida:

```{powershell}
1
2
3
4
```

🟦 continue — saltar a la siguiente iteración

✔ ¿Qué hace?

**continue** no termina el bucle, sino que salta el resto del código dentro del bucle y pasa directamente a la siguiente iteración.

✔ ¿Para qué sirve?

- Para ignorar casos específicos.
- Para evitar anidar muchos if.
- Para limpiar la lógica del bucle.
- Para validar datos antes de procesarlos.

✔ Ejemplo simple

```{python}
i = 1
while i <= 10:
    if i % 2 == 0:
        i += 1
        continue   # Saltamos los pares
    print(i)
    i += 1
```

Salida:

```{powershell}
1
3
5
7
9

```

## Paso 12:

Implementa un control para la compra, en donde se impide adicionar mas de un animal por especie.

## Paso 13:

Implementa la adición de fecha de compra, para ello, hace uso de la biblioteca datetime.
Esto finaliza el proceso de compra, actualizando el objeto Compras con un listado de todas las mascotas.

## Paso 14:

Implementa la función para ver el historial de ventas.
Modifica el formato de fecha previamente adicionada, para que se ajuste mejor al formato esperado (YYYY-MM-DD HH:MM:SS)
Asocia el menu con esta nueva funcionalidad.

## Paso 15:

Modifica el menú previamente diseñado, para que tenga en cuenta las condiciones de salidad y se ejecute dentro de un bucle.
