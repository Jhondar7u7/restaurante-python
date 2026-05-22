"""Jhonatan David Rodríguez Alfonso
213022_711
Escuela de Ciencias Básicas, Tecnología e Ingeniería / ECBTI
Código Fuente: autoría propia con apoyo de Copilot
"""
# Se crea el menu del restaurante con diversas categorias y precios

menu = [
    ["Limonada Natural",    "Bebidas",        8.500],
    ["Jugo de Maracuyá",    "Bebidas",       12.000],
    ["Agua Mineral",        "Bebidas",        5.000],
    ["Cerveza Artesanal",   "Bebidas",       18.000],
    ["Bandeja Paisa",       "Plato Principal",28.000],
    ["Ajiaco Bogotano",     "Plato Principal",22.000],
    ["Empanadas (x3)",      "Entrada",        9.500],
    ["Mousse de Maracuyá",  "Postre",        11.000],
]

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    # Desempaqueta la información del producto
    categoria_producto = producto[1]
    precio_base        = producto[2]

    # Aplica 15% de descuento solo si AMBAS condiciones son verdaderas
    if categoria_producto == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * 0.85
    else:
        precio_final = precio_base

    return precio_final

CATEGORIA_PROMO = "Bebidas"
UMBRAL_PRECIO   = 10.000

resultados = []  # lista para almacenar los resultados con precios finales calculados

for producto in menu:
    precio_final = calcular_precio_final(producto, CATEGORIA_PROMO, UMBRAL_PRECIO)
    resultados.append([producto[0], producto[1], producto[2], precio_final])

print("=" * 62)
print(f"{'MENÚ DEL RESTAURANTE — PROMOCIÓN ACTIVA':^62}")
print(f"{'Categoría: ' + CATEGORIA_PROMO + ' | Precio > $' + str(UMBRAL_PRECIO):^62}")
print("=" * 62)
print(f"{'Producto':<22} {'Categoría':<16} {'Base':>8} {'Final':>9}")
print("-" * 62)

for fila in resultados:
    nombre    = fila[0]
    categoria = fila[1]
    base      = fila[2]
    final     = fila[3]
    indicador = " *" if final < base else ""
    print(f"{nombre:<22} {categoria:<16} ${base:>7,.3f} ${final:>7,.3f}{indicador}")

print("=" * 62)
print("  * = Descuento del 15% aplicado")