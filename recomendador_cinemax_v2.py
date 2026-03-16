print("=== Sistema de Recomendación CineMax v2 ===")

# Pedir nombre
usuario = input("Ingrese su nombre: ")

print("\n¿Qué desea hacer?")
print("1. Recomendación de película")
print("2. Recomendación de producto")

opcion = input("Seleccione una opción (1 o 2): ")

# ----------------------------
# RECOMENDACION DE PELICULAS
# ----------------------------

if opcion == "1":

    print("\nGéneros disponibles:")
    print("accion, comedia, drama, ciencia ficcion, terror")

    genero = input("Ingrese su género favorito: ").lower()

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

    elif genero == "":
        recomendacion = "No indicaste género"
        extra = "Te recomendamos la película popular: Avatar"

    else:
        recomendacion = "No tenemos recomendación para ese género"
        extra = "Te recomendamos ver una película popular: Avengers"

    print("\nHola", usuario)
    print("Te recomendamos ver:", recomendacion)
    print(extra)


# ----------------------------
# RECOMENDACION DE PRODUCTOS
# ----------------------------

elif opcion == "2":

    print("\nProductos disponibles:")
    print("celular, portatil, televisor, libro, consola")

    producto = input("Ingrese el producto que compró: ").lower()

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

    elif producto == "":
        recomendacion = "No indicaste producto"
        extra = "Te recomendamos un producto popular: audífonos bluetooth"

    else:
        recomendacion = "No tenemos recomendación para ese producto"
        extra = "Te recomendamos revisar los productos más vendidos"

    print("\nHola", usuario)
    print("También te podría interesar:", recomendacion)
    print(extra)

else:
    print("Opción no válida")