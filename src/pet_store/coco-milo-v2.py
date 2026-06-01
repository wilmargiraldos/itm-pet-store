# =========================================================================================
#CREAR un Sistema básico de gestión para una tienda de mascotas escrito en Python:
#Este código utiliza conceptos fundamentales como variables, entrada y salida de datos por pantalla.
#Bucles, tuplas, funciones, listas, diccionarios, clases de datos y condicionales, entre otros.
# =========================================================================================
#Paso_INICIAL: Importa el módulo datetime de Python para registrar y mostrar la fecha y hora exacta.
#Aplicada a cada animal comprado y en el carrito.
#Explicación:Se importa desde la librería estándar de Python el módulo llamado "datetime"
from datetime import datetime
 
# =========================================================================================
# SECCIÓN 1: BIENVENIDA AL USUARIO o CLIENTE
# =========================================================================================
# Muestra un banner visual en la consola para dar la bienvenida a la tienda.
#eL cabezote del proyecto con el print que significa imprimir
 
print("◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘")
print("◘◘                               BIENVENIDO A TU                             ◘◘")
print("◘◘               🐾LA TIENDA DE MASCOTAS FAVORITA 🐾 COCO & MILO🐾          ◘◘")
print("◘◘                            ¡Tu mejor amigo te espera!                     ◘◘")
print("◘◘   🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾🐾  ◘◘")
print("◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘")
 
# =========================================================================================
# SECCIÓN 2: VARIABLES GLOBALES E INVENTARIO INICIAL
# =========================================================================================
# Definimos el inventario inicial de los animales y calculamos el total general.
 
# Declaramos tres variables y les asignamos datos numéricos (enteros)
 
num_perros = 10
num_gatos = 8
num_pajaros = 25
# num_conejos = 7 (Variable comentada, no se toma en cuenta en el código actual)
 
print("🐶" , "🐱" , "🦜")
# Calculamos el total de animales sumando las variables anteriores y guardándolo en 'animales_totales'
animales_totales = num_perros + num_gatos + num_pajaros
 
# =========================================================================================
# SECCIÓN 3: CAPTURA DE DATOS DEL USUARIO
# =========================================================================================
# Se solicita el nombre y apellido del usuario para personalizar la experiencia.
 
print("")
print("👤 Por favor ingrese su Nombre ")
nombre = input()  # Detiene la ejecución esperando que el usuario escriba su nombre
 
print("")
print("👤 Por favor ingrese su Apellido ")
apellido = input()  # Detiene la ejecución esperando que el usuario escriba su apellido
 
# Concatenación: Juntamos el nombre y el apellido. Se agrega un espacio en blanco " "
# en el medio para evitar que los textos queden pegados.
nombre_completo = nombre + " " + apellido
 
# Mostramos el saludo personalizado utilizando la variable 'nombre_completo'
print("")
print("Gracias por Visitar la Tienda de Mascotas, Bienvenido(a): ✨", nombre_completo)
print()
print("=========================================================================================")
 
# =========================================================================================
# SECCIÓN 4: BASE DE DATOS DE COMPRAS (GLOBAL)
# =========================================================================================
# Definimos la lista donde se almacenará el historial de todas las ventas realizadas.
 
# Definimos la lista 'Compras' vacía al inicio. Al declararse de manera global,
# será visible y accesible para todas las funciones del programa.
Compras = []
 
# =========================================================================================
# SECCIÓN 5: DEFINICIÓN DE FUNCIONES DEL SISTEMA
# =========================================================================================
# Bloques de código reutilizables que realizan tareas específicas cuando son invocados.
 
def mostrar_menu():
    """Muestra de forma visual las opciones disponibles en el sistema."""
    print("")
    print("🐶"  "🐱"  "🦜" "🐶"  "🐱"  "🦜" "🐶"  "🐱"  "🦜" "🐶"  "🐱"  "🦜" "🐶"  "🐱"  "🦜""🐶" )
    print("=========================================================================================")
    print("🐾 MENÚ DE OPCIONES COCO & MILO 🐾:")
    print("1: 📊 Conocer cuántos animales tiene la tienda")
    print("2: 🛒 Comprar un animal")
    print("3: 📋 Ver historial de compras de la tienda")
    print("4: ❌ Salir del programa")
 
 
def mostrar_inventario():    
    """Imprime en pantalla la cantidad de animales por especie y el total general."""
    print(" Actualmente contamos con:")
    print("Perros:", num_perros, "Gatos:", num_gatos, "Pájaros:", num_pajaros)
    print("En total tenemos: ", animales_totales, "animales. ")
 
 
def comprar_animal():
    """Permite al usuario armar un carrito de compras y registrar la adquisición."""
    carrito = []  # Definimos una lista vacía local para almacenar los animales de esta sesión de compra
 
    while True:  # Ciclo infinito para pedir animales hasta que el usuario decida finalizar
        print("¿Qué animal deseas comprar en la tienda Mascotas ♥♥♥? Solo puedes incluir 1 de cada especie")
        print("Escribe F para terminar la lista, o V para ver tu carrito")
        animal = input()  # Captura la entrada del usuario
       
        if animal == "F":
            break  # Rompe el ciclo 'while' si el usuario ingresa 'F' para terminar la compra
           
        if animal == "V":
            print(f"Tu carrito de compras contiene: {carrito}")  
            continue  # Salta el resto del ciclo y vuelve al inicio para pedir otra instrucción
           
        # Validación: Si el animal no está en el carrito, se agrega; si ya existe, avisa al usuario
        if animal not in carrito:
            carrito.append(animal)  # Añade el animal ingresado al final de la lista del carrito
        else:
            print("Ese animal ya se encuentra en tu carrito")
           
    # Muestra el resumen final de los productos agregados al carrito
    print("El contenido de tu carrito es:")
    for animal in carrito:  # Recorre e imprime cada elemento del carrito en líneas separadas
        print("   ", animal)
 
    # Registro de la compra: Obtenemos la fecha y hora exacta con datetime.now()
    fecha = datetime.now()
   
    # Guardamos los datos de la compra como una tupla (Nombre, Carrito, Fecha) dentro de la lista global Compras
    Compras.append((nombre_completo, carrito, fecha))
 
 
def mostrar_compras():
    """Recorre e imprime el historial de todas las compras realizadas en la sesión."""
    print("")
    print("**** COMPRAS REALIZADAS 🐶  🐱  🦜***")
   
    # Recorremos la lista global de compras usando un bucle 'for'
    for compra in Compras:
        # Cada 'compra' es una tupla. Accedemos a sus elementos mediante índices:
        # compra[0] -> Nombre del cliente
        # compra[1] -> Lista de animales en su carrito
        # compra[2] -> Fecha y hora del registro
        print(f"   {compra[0]} compró {compra[1]} en la fecha: {compra[2]}")
 
 
# =========================================================================================
# SECCIÓN 6: CICLO PRINCIPAL DEL PROGRAMA (CONTROL DE FLUJO)
# =========================================================================================
# Es el motor que mantiene vivo el programa e interactúa directamente con el menú elegido.
 
while True:  # Crea un bucle infinito que mantendrá el programa ejecutándose repetidamente
    mostrar_menu()  # Invoca la función para imprimir las opciones en pantalla
   
    # Evaluamos la entrada del usuario convirtiendo el texto ingresado a un número entero (int)
    respuesta = int(input())
   
    # Estructura condicional (if-elif) para dirigir el programa según el número digitado
    if respuesta == 1:
        mostrar_inventario()  # Llama a la función que muestra el conteo de animales
    elif respuesta == 2:
        comprar_animal()      # Llama a la función interactiva para comprar
    elif respuesta == 3:
        mostrar_compras()     # Llama a la función que lista el histórico de adquisiciones
    elif respuesta == 4:
        print("Saliendo del programa... ¡Gracias por tu visita!")
        break  # Rompe el bucle infinito principal, terminando por completo la ejecución del script
   
print("")
print("=========================================================================================")  