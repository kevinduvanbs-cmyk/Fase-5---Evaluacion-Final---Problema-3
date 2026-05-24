#Kevin Ballesteros
# CURSO: Fundamentos de Programación (213022)
# FASE 5: Evaluación Final POA
# PROBLEMA 3: Auditoría de Inventario

# 1. FUNCIÓN: Determino la cantidad exacta a pedir para un artículo
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Lógica de negocio:
    - Si el Stock Actual es menor al Stock Mínimo, se pide la diferencia.
    - Si el Stock Actual es suficiente, la cantidad a pedir es cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# 2. PROGRAMA PRINCIPAL
def main():
    print("=== SISTEMA DE AUDITORÍA DE INVENTARIO ===")
    
    # Matriz inicial con 5 artículos: [Código, Nombre, Stock Actual, Stock Mínimo]
    # Cumple con el requisito de tener al menos 5 filas de datos.
    inventario = [
        ["A001", "Arroz 1kg", 15, 50],
        ["A002", "Aceite de Girasol", 45, 30],
        ["A003", "Lentejas 500g", 8, 20],
        ["A004", "Leche Entera 1L", 60, 40],
        ["A005", "Azúcar Refinada", 5, 25]
    ]
    
    # Lista para almacenar los resultados del informe de pedidos
    lista_pedidos = []
    
    # Recorrido de la matriz mediante un ciclo repetitivo (for)
    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Llamado al módulo/función para calcular la cantidad a solicitar
        cantidad_solicitada = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        # Se guarda el resultado (Nombre del artículo y la cantidad exacta)
        lista_pedidos.append([nombre, cantidad_solicitada])
    
    # 3. SALIDA: Imprimir la lista de pedidos generada
    print("\n-------------------------------------------")
    print("INFORME DE PEDIDOS (REABASTECIMIENTO)")
    print("-------------------------------------------")
    print(f"{'Artículo':<25} | {'Cantidad a Solicitar':<20}")
    print("-------------------------------------------")
    
    for pedido in lista_pedidos:
        print(f"{pedido[0]:<25} | {pedido[1]:<20}")
        
    print("-------------------------------------------")

# Ejecución
if __name__ == "__main__":
    main()