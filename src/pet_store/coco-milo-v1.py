from datetime import datetime

# == == == == == == == == == == == == == == == == == == == == == == == == == == == == == == == == == == == == == == ==
# Paso_INICIAL:
# Explicación:trae o se importa desde la librería estandar de Python el módulo llamado "datetime"
# Ahora te sirve para registrar el día y la hora exacta en la que se realiza una compra y la muestra en el carrito.

# CREAR un Sistema básico de gestión para una tienda de mascotas escrito en Python:
# Este código utiliza conceptos fundamentales como variables, entrada y salida de datos por pantalla.
# Bucles tuplas, funciones, listas, diccinarios, tipos de datos y condicionales, entre otros.


# ======================================================================
# Paso:1-----------------------------------------------------------------
# Inicio a nuestro primer proyecto de Mascotas
# Inicamos el cabezote del proyecto con el print que signifiaca imprimir
print("◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘")
print("◘◘◘◘◘◘◘◘◘◘◘◘◘ Bienvenidos a la Tienda  ◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘")
print("◘◘◘◘◘◘◘◘◘◘◘◘◘ de Mascotas Coco y Milo. ◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘")
print("◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘")


# ======================================================================
# Paso:2--------------------------------------------------------------------------------------------
# Declarar tres variables con diferentes tipos de mascotas y cantidad de datos asignados númericos y enteros diferentes
num_perros = 10
num_gatos = 8
num_pajaros = 25


# ======================================================================
# Paso:3
# Declaramos variable peración que haga la totalidad de mascotas sin mostrar por pantalla hasta el momento
animales_totales = num_perros + num_gatos + num_pajaros


# ======================================================================
# Paso:4
# Lograr pedir datos por pantalla al usuario
# Pedir que ingrese sus nombres y apellidos
print("")
print(" Por favor ingrese sus nombres")
# Asignar variable que muestre los nombres digitado por el usuario
nombre = input()
print(" ")
# Asignar variable que muestre los apellidos digitado por el usuario
print(" Por favor ingrese sus apellidos")
apellido = input()
print(" ")


# ======================================================================
# Paso:5
# Aplicar en concepto CONCATENAR, con el fin de unir los nombres y los apellidos en pantalla
# Crear una variable operativa que ayude a mostrar en pantalla nombres y apellidos.
# La cual permanece invisible por el momento
nombre_completo = nombre + " " + apellido


# ======================================================================
# Paso:6
# Ahora se muestra por pantalla los nombres y apellidos correspondientes al usuario y le damos un saludo.
print(" ")
print(
    " Gracias por visitar la tienda de mascotas Coco y Milo, Bienvenido(a):",
    nombre_completo,
)
print(" ")
print("======================================================================")
print("======================================================================")


# ==============================================================================
# Paso:7
# Ahora aprendemos a crear listas  y tuplas ()
# Iniciamos con una lista Vacía llamada "Compras" ya declarada cualquier función del programa podrá leerla o modificarla
Compras = []


# ==============================================================================
# Paso:8
# Ahora crear un menu de opciones y que las muestre por pantalla
# Explicar: Definir (def), es una función que nos va mostrar el menu llamado
# mostrar_menu(). cuando el programa lo llame, simplemente imprimirá en pantalla
# Las opciones númericas disponible para el usuario.


def mostrar_menu():
    print(" ")
    print("======================================================================")
    print(" Seleccione la opción que deseas ")
    print(" 1: Conocer cuántos animales tiene la tienda")
    print(" 2: Comprar un animal")
    print(" 3: Mostrar compras")
    print(" 4: Salir del programa")


# ==============================================================================
# Paso:9
# Ahora aprendemos a definir y crear funciones
# Ejemplo: "def" = define: se usa para crear y diseñar mis propias herramientas y lograr personalizarlas. Además en python se
# Usa para guardar un bloque de instrucciones y no repetirlas.
# Explicar: Definir (def), es una función que nos va mostrar el menu llamado
# "def mostrar_inventario():" cuando el programa lo llame, simplemente imprimirá en pantalla
# las opciones númericas disponible para el usuario.


def mostrar_inventario():
    print("Actualmente contamos con:")
    print("Perros:", num_perros, "Gatos:", num_gatos, "Pajaros:", num_pajaros)
    print(" En total tenemos:  ", animales_totales, "animales:  ")


# De este modo se define la función que lee las variables que declaramos al
# Al principio y muestra al usuario cuantas mascotas hay disponibles de cada tipo y el total de estas.


# ========================================================================================
# Paso:10
# Ahora aprendemos a definir y crear la función función de compras
# def comprar_animal(): //definir la funcion para simular la compra//
# Lo primer es crear la lista vacía llamada "carrito = []", la cual existira mientras esta funcion se ejecuta.


def comprar_animal():
    carrito = []  # lista vacía llamada "carrito = []

    # ========================================================================================
    # Paso:11
    # Iniciar un bucle (ciclo) infinito. Se repetirá una y otra hasta que encuentre una instruccion que lo detenga
    # o de Salida (break)
    # Declaramos una variable llamada animal "animal = input()"
    # Aplicamos un If para V o para la F ver.
    while True:
        print(
            "¿Qué animal desea comprar en la tienda? solo puede incluir uno de cada especie"
        )
        print("Escriba F para terminar, o V para ver el carrito")
        animal = input()

        if animal == "F":
            break

        # Si el usuario escribe la F, mayúscula, la instruccion break rompe de inmediato el ciclo While o mientras,
        # y asi detiene la toma de pedidos.
        # F antes de una lista es colocarlo estilo
        # En la opción del usuario V, vamos aplicar la PALABRA CLAVE EN PYTHON llamana continue, la cual hace que python salte directamente al ini
        # al inicio del ciclo white, para pedir otra opción, ignorando las líneas de código que están abajo.
        if animal == "V":
            print(f" Su carro de compras contiene {carrito}")
            continue
        # Si el usuario escribe la V mayúscula va imprimir el contenido de la lista actual del carrito.
        # La f" es: sirve para imprimir un mensaje en la pantalla de forma formateada, rellenando los datos de forma dinamica, con la información
        # Con la informacipon que hay dentro de las listas o tuplas, llamada compra
        # f"-string (cadena formateada)

        # ========================================================================================
        # Paso:12
        # Crear un control de cumplimiento para no comprar mas de una mascota de la misma especie.

        if animal not in carrito:
            carrito.append(animal)
        else:
            print("Ese animal ya se encuentra en tu carrito de compras")
            print("El contenido de tu carrito es:")
        # Control para no duplicar el animal. Si el animal que escribio el usuario "NO esta = (not in)", en el carrito, se puede agregar
        # usando .append(). si ya existe, va el ELSE e imprime el aviso de advertencia.
        for animal in carrito:
            print(" ", animal)
        # despues de salir bucle, cuando el usuario digita la "F"
        # El ciclo para o for lo que hace es recorrer la lista de carrito, elemento por elemento
        # e imprime cada animal con una pequeña sangria.

    # ========================================================================================
    # Paso:13
    # crear un código que permita ver la fecha de compra de cada animal en el carrito de compras
    # significa que estan dentro del ciclo for
    # mostrar la lista de compra con datos ordenados en compras una tupla con un grupo de datos ordenados en parentesis
    fecha = datetime.now()
    Compras.append((nombre_completo, carrito, fecha))
    # compras.append((nombre_completo, carrito, fecha)) significa tres cosas: el nombre del cliente,
    # su carrito completo y la fecha de la transacción.


# ========================================================================================
# Paso:14 es ver el Historial de ventas
# define la función encargada de listar el historial de ventas global y transacciones que se han acumulado en la tienda.
def mostrar_compras():
    print(" ")
    print("***LISTA DE COMPRAS REALIZADAS***")

    # va un ciclo for para que revise cada tupla
    for compra in Compras:
        print(f"  {compra[0]}  compró {compra[1]}  en {compra[2]}")

    # el ciclo for revisa cada elemento cada tupla, dentro de la lista general compras, mediante indices, accede a sus partes internas
    # usando compras   {compra[0]nombre completo}   compró    {compra[1] lista del carrito}  en {compra[2]" fecha guardada})
    # Lo imprime de forma elegante usando el texto formal f" - string.


# ========================================================================================
# Paso:15 Ciclo principal del programa llamado menú interactivo
while True:
    mostrar_menu()
    respuesta = int(input())

    if respuesta == 1:
        mostrar_inventario()
    elif respuesta == 2:
        comprar_animal()
    elif respuesta == 3:
        mostrar_compras()
    elif respuesta == 4:
        print("Salir del programa")
        break
