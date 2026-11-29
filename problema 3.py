# Programa para controlar el inventario de artículos

# Matriz con código, nombre, stock actual y stock mínimo
inventario = [
    [101, "Café", 8, 15],
    [102, "Arroz", 20, 10],
    [103, "Azúcar", 5, 12],
    [104, "Aceite", 10, 10],
    [105, "Leche", 3, 8]
]

# Función para calcular la cantidad que se debe solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Mostrar los resultados del inventario
print("CONTROL DE INVENTARIO Y REABASTECIMIENTO")
print("-----------------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad que se debe solicitar:", cantidad_pedir)
    print("-----------------------------------------")