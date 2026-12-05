
# PROBLEMA 2: PROMOCIONES DE MENU DE UN RESTAURANTE

# 1. Datos iniciales: matriz de productos
menu = [
    ["Hamburguesa", "Comidas rapidas", 25000],
    ["Perro caliente", "Comidas rapidas", 18000],
    ["Pizza", "Comidas rapidas", 30000],
    ["Ensalada", "Saludable", 15000],
    ["Papas fritas", "Comidas rapidas", 22000],
    ["Jugo natural", "Bebidas", 8000]
]

# 2. Constantes de la promocion
CATEGORIA_OBJETIVO = "Comidas rapidas"
UMBRAL_PRECIO = 20000
DESCUENTO = 0.15

# 3. Funcion para calcular el precio final
def calcular_precio(precio, categoria):

    if categoria == CATEGORIA_OBJETIVO and precio > UMBRAL_PRECIO:
        precio_final = precio - (precio * DESCUENTO)
    else:
        precio_final = precio

    return precio_final


# 4. Programa principal
print("==========================================")
print("       PROMOCIONES DEL RESTAURANTE")
print("==========================================")

# Recorrer la matriz de productos
for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Calcular el precio final
    precio_final = calcular_precio(precio_base, categoria)

    # Mostrar los resultados
    print("------------------------------------------")
    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio base: $", format(precio_base, ","))
    print("Precio final: $", format(int(precio_final), ","))

print("------------------------------------------")
print("Fin del programa")
