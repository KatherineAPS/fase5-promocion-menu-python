# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022B_2204)
Fase 5 - Evaluación Final POA - Problema 2

Estudiante: Katherine Alejandra Pinzon Suesca
Programa: 20303 – Ingeniería Electrónica
Centro: CEAD José Acevedo y Gómez

Descripción:
    Un restaurante gestiona su menú mediante una matriz con el formato
    [Nombre del producto, Categoría, Precio base].
    El programa aplica una promoción del 15 % a los productos que:
        - pertenezcan a la categoría objetivo, y
        - tengan un precio base MAYOR al umbral establecido.
    Si no se cumplen ambas condiciones se mantiene el precio base.
    Al final muestra el nombre, el precio base y el precio final de cada producto.
"""

# ---------------------------------------------------------------------------
# Constantes de la promoción (valores previamente definidos)
# ---------------------------------------------------------------------------
CATEGORIA_OBJETIVO = "Plato fuerte"   # categoría a la que aplica la promoción
UMBRAL_PRECIO = 30000                 # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 15             # porcentaje de descuento a aplicar

# Posiciones (columnas) de cada dato dentro de una fila de la matriz
COL_NOMBRE = 0
COL_CATEGORIA = 1
COL_PRECIO = 2

# ---------------------------------------------------------------------------
# Matriz del menú: [Nombre del producto, Categoría, Precio base]
# 9 productos de 4 categorías diferentes (el enunciado pide mínimo 6)
# ---------------------------------------------------------------------------
menu = [
    ["Bandeja paisa",          "Plato fuerte", 38000],
    ["Ajiaco santafereño",     "Plato fuerte", 32000],
    ["Sobrebarriga en salsa",  "Plato fuerte", 30000],
    ["Arroz con pollo",        "Plato fuerte", 25000],
    ["Picada para compartir",  "Entrada",      45000],
    ["Empanadas x3",           "Entrada",       9000],
    ["Limonada de coco",       "Bebida",       10000],
    ["Jugo natural",           "Bebida",        7000],
    ["Postre de natas",        "Postre",       11000],
]


# ---------------------------------------------------------------------------
# Funciones (módulos)
# ---------------------------------------------------------------------------
def aplica_promocion(categoria, precio_base, categoria_objetivo, umbral):
    """Retorna True si el producto cumple LAS DOS condiciones de la promoción."""
    return categoria == categoria_objetivo and precio_base > umbral


def calcular_precio_final(categoria, precio_base,
                          categoria_objetivo=CATEGORIA_OBJETIVO,
                          umbral=UMBRAL_PRECIO,
                          porcentaje=PORCENTAJE_DESCUENTO):
    """Calcula el precio final de un producto.

    Si cumple las condiciones se descuenta el porcentaje indicado;
    en caso contrario se mantiene el precio base.
    """
    if aplica_promocion(categoria, precio_base, categoria_objetivo, umbral):
        descuento = precio_base * porcentaje / 100
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final


def formato_pesos(valor):
    """Convierte un número a texto con formato de pesos: 38000 -> $38.000"""
    return "$" + format(round(valor), ",").replace(",", ".")


def mostrar_reporte(matriz_menu):
    """Recorre la matriz, calcula el precio final de cada producto y lo muestra."""
    print("=" * 78)
    print("        RESTAURANTE - REPORTE DE PRECIOS CON PROMOCIÓN")
    print("=" * 78)
    print("Promoción: " + str(PORCENTAJE_DESCUENTO) + " % de descuento en la categoría '"
          + CATEGORIA_OBJETIVO + "'")
    print("           para productos con precio base mayor a " + formato_pesos(UMBRAL_PRECIO))
    print("-" * 78)
    print(f"{'Producto':<25}{'Categoría':<15}{'Precio base':>13}{'Precio final':>14}  Promo")
    print("-" * 78)

    productos_con_promocion = 0
    for fila in matriz_menu:
        nombre = fila[COL_NOMBRE]
        categoria = fila[COL_CATEGORIA]
        precio_base = fila[COL_PRECIO]

        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final < precio_base:
            marca = "Sí"
            productos_con_promocion = productos_con_promocion + 1
        else:
            marca = "No"

        print(f"{nombre:<25}{categoria:<15}{formato_pesos(precio_base):>13}"
              f"{formato_pesos(precio_final):>14}  {marca}")

    print("-" * 78)
    print("Total de productos en el menú: " + str(len(matriz_menu)))
    print("Productos con promoción aplicada: " + str(productos_con_promocion))
    print("=" * 78)


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    mostrar_reporte(menu)
