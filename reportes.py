# ============================================================
# TALLER MECÁNICO MELGAR
# MÓDULO 8 - DASHBOARD Y REPORTES
# Lenguaje: Python
# ============================================================


# ============================================================
# IMPORTAMOS DATOS DE LOS OTROS MÓDULOS
# ============================================================

# Si todavía no has conectado todos los módulos,
# estas listas pueden quedar vacías.

try:
    from modulo7_facturacion import facturas
except ImportError:
    facturas = []


try:
    from modulo6_inventario import inventario
except ImportError:
    inventario = []


try:
    from modulo5_servicios import ordenes
except ImportError:
    ordenes = []


try:
    from modulo4_vehiculos import vehiculos
except ImportError:
    vehiculos = []


try:
    from modulo3_clientes import clientes
except ImportError:
    clientes = []


# ============================================================
# TOTAL DE CLIENTES
# ============================================================

def total_clientes():

    return len(clientes)


# ============================================================
# TOTAL DE VEHÍCULOS
# ============================================================

def total_vehiculos():

    return len(vehiculos)


# ============================================================
# TOTAL DE ÓRDENES
# ============================================================

def total_ordenes():

    return len(ordenes)


# ============================================================
# TOTAL DE FACTURAS
# ============================================================

def total_facturas():

    return len(facturas)


# ============================================================
# VENTAS TOTALES
# ============================================================

def ventas_totales():

    total = 0

    for factura in facturas:

        # No contar facturas anuladas
        if factura.get("estado") != "ANULADA":

            total += factura.get("total", 0)

    return total


# ============================================================
# FACTURAS ANULADAS
# ============================================================

def facturas_anuladas():

    cantidad = 0

    for factura in facturas:

        if factura.get("estado") == "ANULADA":

            cantidad += 1

    return cantidad


# ============================================================
# ÓRDENES PENDIENTES
# ============================================================

def ordenes_pendientes():

    cantidad = 0

    for orden in ordenes:

        estado = orden.get("estado")

        if estado != "Entregado":

            cantidad += 1

    return cantidad


# ============================================================
# PRODUCTOS CON STOCK BAJO
# ============================================================

def productos_stock_bajo():

    cantidad = 0

    for repuesto in inventario:

        stock = repuesto.get("stock", 0)

        stock_minimo = repuesto.get(
            "stock_minimo", 0
        )

        if stock <= stock_minimo:

            cantidad += 1

    return cantidad


# ============================================================
# MOSTRAR DASHBOARD
# ============================================================

def mostrar_dashboard():

    print("\n")

    print("╔══════════════════════════════════════════════╗")
    print("║          TALLER MECÁNICO MELGAR             ║")
    print("║               DASHBOARD                     ║")
    print("╠══════════════════════════════════════════════╣")

    print(
        f"║ 👥 Clientes registrados : "
        f"{total_clientes():>8}             ║"
    )

    print(
        f"║ 🚗 Vehículos registrados: "
        f"{total_vehiculos():>8}             ║"
    )

    print(
        f"║ 🔧 Órdenes de trabajo  : "
        f"{total_ordenes():>8}             ║"
    )

    print(
        f"║ 🧾 Facturas generadas  : "
        f"{total_facturas():>8}             ║"
    )

    print(
        f"║ 💰 Ventas totales      : "
        f"Q{ventas_totales():>10,.2f}        ║"
    )

    print(
        f"║ 📦 Repuestos en stock  : "
        f"{len(inventario):>8}             ║"
    )

    print(
        f"║ ⚠️ Stock bajo          : "
        f"{productos_stock_bajo():>8}             ║"
    )

    print(
        f"║ 🔧 Órdenes pendientes  : "
        f"{ordenes_pendientes():>8}             ║"
    )

    print(
        f"║ ❌ Facturas anuladas   : "
        f"{facturas_anuladas():>8}             ║"
    )

    print("╚══════════════════════════════════════════════╝")


# ============================================================
# REPORTE DE FACTURACIÓN
# ============================================================

def reporte_facturacion():

    print("\n==============================================")
    print("          REPORTE DE FACTURACIÓN")
    print("==============================================")


    if len(facturas) == 0:

        print("\nNo existen facturas registradas.")

        return


    total_ventas = 0


    for factura in facturas:

        if factura.get("estado") != "ANULADA":

            total_ventas += factura.get(
                "total", 0
            )


    print(
        f"\nCantidad de facturas: "
        f"{len(facturas)}"
    )

    print(
        f"Facturas anuladas: "
        f"{facturas_anuladas()}"
    )

    print(
        f"Ventas realizadas: "
        f"Q{total_ventas:,.2f}"
    )


# ============================================================
# REPORTE DE ÓRDENES
# ============================================================

def reporte_ordenes():

    print("\n==============================================")
    print("           REPORTE DE ÓRDENES")
    print("==============================================")


    if len(ordenes) == 0:

        print("\nNo existen órdenes registradas.")

        return


    recibidas = 0

    reparacion = 0

    listas = 0

    entregadas = 0


    for orden in ordenes:

        estado = orden.get("estado")


        if estado == "Recibido":

            recibidas += 1


        elif estado == "En reparación":

            reparacion += 1


        elif estado == "Listo":

            listas += 1


        elif estado == "Entregado":

            entregadas += 1


    print(f"\nTotal de órdenes: {len(ordenes)}")

    print(f"Recibidas: {recibidas}")

    print(f"En reparación: {reparacion}")

    print(f"Listas: {listas}")

    print(f"Entregadas: {entregadas}")


# ============================================================
# REPORTE DE INVENTARIO
# ============================================================

def reporte_inventario():

    print("\n==============================================")
    print("           REPORTE DE INVENTARIO")
    print("==============================================")


    if len(inventario) == 0:

        print("\nNo existen repuestos registrados.")

        return


    print(
        f"\nTotal de repuestos: "
        f"{len(inventario)}"
    )


    bajos = 0


    for repuesto in inventario:

        stock = repuesto.get("stock", 0)

        minimo = repuesto.get(
            "stock_minimo", 0
        )


        if stock <= minimo:

            bajos += 1

            print("\n⚠️ STOCK BAJO")

            print(
                f"Código: "
                f"{repuesto.get('codigo', '')}"
            )

            print(
                f"Repuesto: "
                f"{repuesto.get('nombre', '')}"
            )

            print(
                f"Stock actual: "
                f"{stock}"
            )

            print(
                f"Stock mínimo: "
                f"{minimo}"
            )


    print(
        f"\nProductos con stock bajo: "
        f"{bajos}"
    )


# ============================================================
# REPORTE GENERAL
# ============================================================

def reporte_general():

    print("\n")
    print("╔══════════════════════════════════════════════╗")
    print("║            REPORTE GENERAL                   ║")
    print("╚══════════════════════════════════════════════╝")


    print("\n--- CLIENTES ---")

    print(
        f"Clientes registrados: "
        f"{total_clientes()}"
    )


    print("\n--- VEHÍCULOS ---")

    print(
        f"Vehículos registrados: "
        f"{total_vehiculos()}"
    )


    print("\n--- ÓRDENES ---")

    print(
        f"Órdenes totales: "
        f"{total_ordenes()}"
    )

    print(
        f"Órdenes pendientes: "
        f"{ordenes_pendientes()}"
    )


    print("\n--- FACTURACIÓN ---")

    print(
        f"Facturas: "
        f"{total_facturas()}"
    )

    print(
        f"Facturas anuladas: "
        f"{facturas_anuladas()}"
    )

    print(
        f"Ventas totales: "
        f"Q{ventas_totales():,.2f}"
    )


    print("\n--- INVENTARIO ---")

    print(
        f"Repuestos registrados: "
        f"{len(inventario)}"
    )

    print(
        f"Productos con stock bajo: "
        f"{productos_stock_bajo()}"
    )


    print("\n==============================================")
    print("             FIN DEL REPORTE")
    print("==============================================")


# ============================================================
# MENÚ DE REPORTES
# ============================================================

def menu_reportes():

    while True:

        print("\n")

        print(
            "╔════════════════════════════════════════════╗"
        )

        print(
            "║          DASHBOARD Y REPORTES              ║"
        )

        print(
            "╠════════════════════════════════════════════╣"
        )

        print(
            "║ 1. Dashboard principal                     ║"
        )

        print(
            "║ 2. Reporte de facturación                  ║"
        )

        print(
            "║ 3. Reporte de órdenes                      ║"
        )

        print(
            "║ 4. Reporte de inventario                   ║"
        )

        print(
            "║ 5. Reporte general                          ║"
        )

        print(
            "║ 6. Regresar                                ║"
        )

        print(
            "╚════════════════════════════════════════════╝"
        )


        opcion = input(
            "Seleccione una opción: "
        )


        if opcion == "1":

            mostrar_dashboard()


        elif opcion == "2":

            reporte_facturacion()


        elif opcion == "3":

            reporte_ordenes()


        elif opcion == "4":

            reporte_inventario()


        elif opcion == "5":

            reporte_general()


        elif opcion == "6":

            print(
                "\nRegresando al menú principal..."
            )

            break


        else:

            print(
                "\n❌ Opción incorrecta."
            )


# ============================================================
# EJECUTAR MÓDULO
# ============================================================

if __name__ == "__main__":

    menu_reportes()
    