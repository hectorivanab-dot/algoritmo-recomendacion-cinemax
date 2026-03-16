# Sistema de Recomendación CineMax v2
# Autor: Hector Ivan Amado Betancur

print("=== Sistema de Recomendación CineMax v2 ===")

# Pedir nombre del usuario
usuario = input("Ingrese su nombre: ")

print("\n¿Qué desea hacer?")
print("1. Recomendación de película")
print("2. Recomendación de producto")

# Guardar la opción seleccionada
opcion = input("Seleccione una opción (1 o 2): ")

# ----------------------------
# RECOMENDACIÓN DE PELÍCULAS
# ----------------------------

if opcion == "1":

    # Mostrar géneros disponibles
    print("\nGéneros disponibles:")
    print("accion, comedia, drama, ciencia ficcion, terror")

    # Pedir género favorito
    genero = input("Ingrese su género favorito: ").lower()

    # Evaluar el género ingresado
    if genero == "accion":
        recomendacion = "Misión Imposible"
        extra = "También podrías ver: John Wick"

    elif genero == "comedia":
        recomendacion = "Son como niños"
        extra = "También podrías ver: ¿Qué pasó ayer?"

    elif genero == "drama":
        recomendacion = "En busca de la felicidad"
        extra = "También podrías ver: Forrest Gump"

    elif genero == "ciencia ficcion":
        recomendacion = "Interestelar"
        extra = "También podrías ver: Matrix"

    elif genero == "terror":
        recomendacion = "El conjuro"
        extra = "También podrías ver: La noche del demonio"

    # Si el usuario no escribe nada
    elif genero == "":
        recomendacion = "No indicaste género"
        extra = "Te recomendamos la película popular: Avatar"

    # Si el género no está en la lista
    else:
        recomendacion = "No tenemos recomendación para ese género"
        extra = "Te recomendamos ver una película popular: Avengers"

    # Mostrar resultado
    print("\nHola", usuario)
    print("Te recomendamos ver:", recomendacion)
    print(extra)


# ----------------------------
# RECOMENDACIÓN DE PRODUCTOS
# ----------------------------

elif opcion == "2":

    # Mostrar productos disponibles
    print("\nProductos disponibles:")
    print("celular, portatil, televisor, libro, consola")

    # Pedir producto comprado
    producto = input("Ingrese el producto que compró: ").lower()

    # Evaluar el producto ingresado
    if producto == "celular":
        recomendacion = "Audífonos"
        extra = "También podrías comprar: protector de pantalla"

    elif producto == "portatil":
        recomendacion = "Mouse"
        extra = "También podrías comprar: base refrigerante"

    elif producto == "televisor":
        recomendacion = "Barra de sonido"
        extra = "También podrías comprar: soporte de pared"

    elif producto == "libro":
        recomendacion = "Lámpara de lectura"
        extra = "También podrías comprar: separador de páginas"

    elif producto == "consola":
        recomendacion = "Control adicional"
        extra = "También podrías comprar: videojuegos nuevos"

    # Si el usuario no escribe nada
    elif producto == "":
        recomendacion = "No indicaste producto"
        extra = "Te recomendamos un producto popular: audífonos bluetooth"

    # Si el producto no está en la lista
    else:
        recomendacion = "No tenemos recomendación para ese producto"
        extra = "Te recomendamos revisar los productos más vendidos"

    # Mostrar resultado
    print("\nHola", usuario)
    print("También te podría interesar:", recomendacion)
    print(extra)


# Si la opción inicial no es válida
else:
    print("Opción no válida. Debes seleccionar 1 o 2.")
    # Fin del programa
    # print("Gracias por usar el sistema de recomendación CineMax v2. ¡Hasta luego!")
    #Hector Ivan Amado Betancur y Juan sebastian Angel Panche