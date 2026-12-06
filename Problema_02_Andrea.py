def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral, descuento=0.15):
    """Calcula el precio final de un producto si cumple categoría y umbral."""
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - descuento)
    return precio_base


def procesar_menu(menu, categoria_objetivo, umbral, descuento=0.15):
    """Evalúa la promoción en cada producto de la matriz y muestra los resultados."""
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral, descuento
        )

        print(
            f"Producto: {nombre} | Categoría: {categoria} | "
            f"Precio base: ${precio_base:,.0f} | Precio final: ${precio_final:,.0f}"
        )


def main():
    # Matriz [Nombre del producto, Categoría, Precio base] con 6 productos de distintas categorías
    menu = [
        ["Bandeja Paisa", "Platos fuertes", 32000],
        ["Sancocho", "Sopas", 24000],
        ["Jugo Natural", "Bebidas", 7000],
        ["Torta de Chocolate", "Postres", 11000],
        ["Ensalada César", "Ensaladas", 18000],
        ["Pasta Alfredo", "Platos fuertes", 25000],  # Caso borde: igual al umbral (25000)
    ]

    categoria_objetivo = "Platos fuertes"
    umbral = 25000

    print(
        f"Promoción activa: 15% de descuento en '{categoria_objetivo}' "
        f"con precio base mayor a ${umbral:,.0f}.\n"
    )
    procesar_menu(menu, categoria_objetivo, umbral)


if __name__ == "__main__":
    main()