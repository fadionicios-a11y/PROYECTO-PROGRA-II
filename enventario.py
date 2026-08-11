# ============================================================
# TALLER MECÁNICO MELGAR
# MÓDULO 6 - INVENTARIO DE REPUESTOS
# ============================================================


# ============================================================
# LISTA PRINCIPAL DEL INVENTARIO
# ============================================================

inventario = []


# ============================================================
# FUNCIÓN PARA BUSCAR UN REPUESTO POR CÓDIGO
# ============================================================

def buscar_por_codigo(codigo):

    for repuesto in inventario:

        if repuesto["codigo"] == codigo:
            return repuesto

    return None


# ============================================================
# REGISTRAR REPUESTO
# ============================================================

def registrar_repuesto():

    print("\n==============================================")
    print("          REGISTRO DE REPUESTO")
    print("==============================================")


    codigo = input("Código del repuesto: ").strip()


    # Verificar si el código ya existe

    if buscar_por_codigo(codigo) is not None:

        print("\n❌ ERROR: El código ya está registrado.")
        return


    nombre = input("Nombre del repuesto: ").strip()

    categoria = input("Categoría: ").strip()


    # Validar precio

    while True:

        try:

            precio = float(input("Precio de venta: Q"))

            if precio < 0:

                print("❌ El precio no puede ser negativo.")

            else:

                break

        except ValueError:

            print("❌ Ingrese un precio válido.")


    # Validar existencia

    while True:

        try:

            stock = int(input("Cantidad inicial: "))

            if stock < 0:

                print("❌ La cantidad no puede ser negativa.")

            else:

                break

        except ValueError:

            print("❌ Ingrese una cantidad válida.")


    # Stock mínimo

    while True:

        try:

            stock_minimo = int(
                input("Stock mínimo permitido: ")
            )

            if stock_minimo < 0:

                print("❌ El stock mínimo no puede ser negativo.")

            else:

                break

        except ValueError:

            print("❌ Ingrese un número válido.")


    nuevo_repuesto = {

        "codigo": codigo,

        "nombre": nombre,

        "categoria": categoria,

        "precio": precio,

        "stock": stock,

        "stock_minimo": stock_minimo
    }


    inventario.append(nuevo_repuesto)


    print("\n==============================================")
    print("     ✅ REPUESTO REGISTRADO CORRECTAMENTE")
    print("==============================================")


# ============================================================
# MOSTRAR INVENTARIO
# ============================================================

def mostrar_inventario():

    if len(inventario) == 0:

        print("\n❌ El inventario está vacío.")
        return


    print("\n==============================================================")
    print("                    INVENTARIO")
    print("==============================================================")


    print(
        f"{'Código':<10}"
        f"{'Repuesto':<25}"
        f"{'Categoría':<18}"
        f"{'Stock':<10}"
        f"{'Precio':<12}"
    )

    print("-" * 75)


    for repuesto in inventario:

        print(
            f"{repuesto['codigo']:<10}"
            f"{repuesto['nombre']:<25}"
            f"{repuesto['categoria']:<18}"
            f"{repuesto['stock']:<10}"
            f"Q{repuesto['precio']:<11.2f}"
        )


    print("==============================================================")


# ============================================================
# BUSCAR REPUESTO
# ============================================================

def buscar_repuesto():

    codigo = input(
        "\nIngrese el código del repuesto: "
    ).strip()


    repuesto = buscar_por_codigo(codigo)


    if repuesto is None:

        print("\n❌ Repuesto no encontrado.")
        return


    print("\n==============================================")
    print("             REPUESTO ENCONTRADO")
    print("==============================================")


    print(f"Código       : {repuesto['codigo']}")
    print(f"Nombre       : {repuesto['nombre']}")
    print(f"Categoría    : {repuesto['categoria']}")
    print(f"Precio       : Q{repuesto['precio']:,.2f}")
    print(f"Existencias  : {repuesto['stock']}")
    print(f"Stock mínimo : {repuesto['stock_minimo']}")


    if repuesto["stock"] <= repuesto["stock_minimo"]:

        print("\n⚠️ ALERTA: STOCK BAJO")


# ============================================================
# ENTRADA DE INVENTARIO
# ============================================================

def entrada_repuesto():

    codigo = input(
        "\nCódigo del repuesto: "
    ).strip()


    repuesto = buscar_por_codigo(codigo)


    if repuesto is None:

        print("\n❌ Repuesto no encontrado.")
        return


    try:

        cantidad = int(
            input("Cantidad que ingresa: ")
        )

        if cantidad <= 0:

            print("\n❌ La cantidad debe ser mayor que cero.")
            return

    except ValueError:

        print("\n❌ Cantidad inválida.")
        return


    repuesto["stock"] += cantidad


    print("\n==============================================")
    print("       ✅ ENTRADA REGISTRADA")
    print("==============================================")

    print(f"Repuesto: {repuesto['nombre']}")
    print(f"Cantidad agregada: {cantidad}")
    print(f"Nuevo stock: {repuesto['stock']}")


# ============================================================
# SALIDA DE INVENTARIO
# ============================================================

def salida_repuesto():

    codigo = input(
        "\nCódigo del repuesto: "
    ).strip()


    repuesto = buscar_por_codigo(codigo)


    if repuesto is None:

        print("\n❌ Repuesto no encontrado.")
        return


    try:

        cantidad = int(
            input("Cantidad que sale: ")
        )

        if cantidad <= 0:

            print("\n❌ La cantidad debe ser mayor que cero.")
            return

    except ValueError:

        print("\n❌ Cantidad inválida.")
        return


    # Verificar existencia suficiente

    if cantidad > repuesto["stock"]:

        print("\n❌ No hay suficiente inventario.")
        print(
            f"Stock disponible: {repuesto['stock']}"
        )

        return


    repuesto["stock"] -= cantidad


    print("\n==============================================")
    print("        ✅ SALIDA REGISTRADA")
    print("==============================================")

    print(f"Repuesto: {repuesto['nombre']}")
    print(f"Cantidad retirada: {cantidad}")
    print(f"Stock restante: {repuesto['stock']}")


    # Alerta de stock

    if repuesto["stock"] <= repuesto["stock_minimo"]:

        print("\n⚠️ ALERTA: STOCK BAJO")
        print("Se recomienda realizar un nuevo pedido.")


# ============================================================
# ELIMINAR REPUESTO
# ============================================================

def eliminar_repuesto():

    codigo = input(
        "\nCódigo del repuesto a eliminar: "
    ).strip()


    repuesto = buscar_por_codigo(codigo)


    if repuesto is None:

        print("\n❌ Repuesto no encontrado.")
        return


    confirmar = input(
        f"¿Eliminar {repuesto['nombre']}? (S/N): "
    ).upper()


    if confirmar == "S":

        inventario.remove(repuesto)

        print("\n✅ Repuesto eliminado correctamente.")

    else:

        print("\nOperación cancelada.")


# ============================================================
# REPORTE DE STOCK BAJO
# ============================================================

def reporte_stock_bajo():

    encontrados = False


    print("\n==============================================")
    print("             REPORTE DE STOCK BAJO")
    print("==============================================")


    for repuesto in inventario:

        if repuesto["stock"] <= repuesto["stock_minimo"]:

            encontrados = True

            print(
                f"\nCódigo: {repuesto['codigo']}"
            )

            print(
                f"Repuesto: {repuesto['nombre']}"
            )

            print(
                f"Stock actual: {repuesto['stock']}"
            )

            print(
                f"Stock mínimo: {repuesto['stock_minimo']}"
            )


    if not encontrados:

        print("\n✅ No existen productos con stock bajo.")


# ============================================================
# MENÚ DE INVENTARIO
# ============================================================

def menu_inventario():

    while True:

        print("\n")
        print("╔════════════════════════════════════════════╗")
        print("║           GESTIÓN DE INVENTARIO            ║")
        print("╠════════════════════════════════════════════╣")
        print("║ 1. Registrar repuesto                      ║")
        print("║ 2. Mostrar inventario                      ║")
        print("║ 3. Buscar repuesto                         ║")
        print("║ 4. Entrada de inventario                   ║")
        print("║ 5. Salida de inventario                    ║")
        print("║ 6. Eliminar repuesto                       ║")
        print("║ 7. Reporte de stock bajo                   ║")
        print("║ 8. Regresar                                ║")
        print("╚════════════════════════════════════════════╝")


        opcion = input(
            "Seleccione una opción: "
        )


        if opcion == "1":

            registrar_repuesto()


        elif opcion == "2":

            mostrar_inventario()


        elif opcion == "3":

            buscar_repuesto()


        elif opcion == "4":

            entrada_repuesto()


        elif opcion == "5":

            salida_repuesto()


        elif opcion == "6":

            eliminar_repuesto()


        elif opcion == "7":

            reporte_stock_bajo()


        elif opcion == "8":

            print("\nRegresando al menú principal...")
            break


        else:

            print("\n❌ Opción incorrecta.")


# ============================================================
# EJECUTAR MÓDULO
# ============================================================

if __name__ == "__main__":

    menu_inventario()