# ----------------------------------------------------
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5
# Problema 3
# Autor: Cristian Montoya
# ----------------------------------------------------

inventario = [

    [101, "Teclado", 8, 15],
    [102, "Mouse", 25, 20],
    [103, "Monitor", 5, 10],
    [104, "Impresora", 12, 12],
    [105, "Memoria USB", 3, 8]

]


def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


print("=" * 70)
print("AUDITORÍA DE INVENTARIO")
print("=" * 70)

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print("-----------------------------------------------")
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad)

print("-----------------------------------------------")
print("Proceso finalizado.")