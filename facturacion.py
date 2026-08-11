# ============================================================
# TALLER MECÁNICO MELGAR
# MÓDULO 7 - SISTEMA DE FACTURACIÓN
# Lenguaje: Python
# ============================================================

from datetime import datetime


# ============================================================
# LISTA DE FACTURAS
# ============================================================

facturas = []


# Número inicial de factura
numero_factura = 10001


# ============================================================
# FUNCIÓN PARA CALCULAR IVA
# ============================================================

def calcular_iva(subtotal):

    return subtotal * 0.12


# ============================================================
# FUNCIÓN PARA CALCULAR DESCUENTO
# ============================================================

def calcular_descuento(subtotal):

    if subtotal >= 5000:

        return subtotal * 0.10

    return 0


# ============================================================
# CREAR FACTURA
# ============================================================

def crear_factura():

    global numero_factura

    print("\n==============================================")
    print("              NUEVA FACTURA")
    print("==============================================")


    # ------------------------------------------
    # DATOS DEL CLIENTE
    # ------------------------------------------

    nombre = input("Nombre del cliente: ").strip()

    if nombre == "":
        print("\n❌ El nombre no puede estar vacío.")
        return


    dpi = input("DPI/NIT del cliente: ").strip()


    # ------------------------------------------
    # DATOS DEL VEHÍCULO
    # ------------------------------------------

    placa = input("Placa del vehículo: ").strip()

    if placa == "":
        print("\n❌ La placa no puede estar vacía.")
        return


    marca = input("Marca del vehículo: ").strip()

    modelo = input("Modelo del vehículo: ").strip()


    # ------------------------------------------
    # SERVICIOS
    # ------------------------------------------

    servicios = []

    subtotal = 0


    print("\n==============================================")
    print("              SERVICIOS REALIZADOS")
    print("==============================================")


    while True:

        nombre_servicio = input(
            "\nNombre del servicio "
            "(0 para terminar): "
        ).strip()


        if nombre_servicio == "0":

            break


        if nombre_servicio == "":

            print("❌ El servicio no puede estar vacío.")
            continue


        # --------------------------------------
        # PRECIO
        # --------------------------------------

        while True:

            try:

                precio = float(
                    input("Precio del servicio: Q")
                )

                if precio < 0:

                    print(
                        "❌ El precio no puede ser negativo."
                    )

                else:

                    break

            except ValueError:

                print("❌ Ingrese un precio válido.")


        servicios.append({

            "nombre": nombre_servicio,

            "precio": precio
        })


        subtotal += precio


        print(
            f"✅ Servicio agregado: "
            f"{nombre_servicio} - Q{precio:,.2f}"
        )


    # Verificar servicios

    if len(servicios) == 0:

        print("\n❌ No se agregaron servicios.")
        return


    # ------------------------------------------
    # CÁLCULOS
    # ------------------------------------------

    iva = calcular_iva(subtotal)

    descuento = calcular_descuento(subtotal)

    total = subtotal + iva - descuento


    # ------------------------------------------
    # MÉTODO DE PAGO
    # ------------------------------------------

    print("\n==============================================")
    print("              MÉTODO DE PAGO")
    print("==============================================")

    print("1. Efectivo")
    print("2. Tarjeta")
    print("3. Transferencia")


    opcion_pago = input(
        "Seleccione método de pago: "
    )


    metodos_pago = {

        "1": "Efectivo",

        "2": "Tarjeta",

        "3": "Transferencia"
    }


    metodo_pago = metodos_pago.get(
        opcion_pago,
        "No especificado"
    )


    # ------------------------------------------
    # FECHA
    # ------------------------------------------

    fecha = datetime.now().strftime(
        "%d/%m/%Y %H:%M"
    )


    # ------------------------------------------
    # CREAR FACTURA
    # ------------------------------------------

    nueva_factura = {

        "numero": numero_factura,

        "fecha": fecha,

        "cliente": nombre,

        "dpi": dpi,

        "placa": placa,

        "marca": marca,

        "modelo": modelo,

        "servicios": servicios,

        "subtotal": subtotal,

        "iva": iva,

        "descuento": descuento,

        "total": total,

        "metodo_pago": metodo_pago,

        "estado": "PAGADA"
    }


    facturas.append(nueva_factura)


    # ------------------------------------------
    # MOSTRAR RESULTADO
    # ------------------------------------------

    print("\n==============================================")
    print("        ✅ FACTURA GENERADA")
    print("==============================================")


    print(f"Factura : #{numero_factura}")

    print(f"Fecha   : {fecha}")

    print(f"Cliente : {nombre}")

    print(f"Placa   : {placa}")

    print(f"Total   : Q{total:,.2f}")

    print(f"Pago    : {metodo_pago}")

    print(f"Estado  : PAGADA")


    numero_factura += 1


# ============================================================
# MOSTRAR UNA FACTURA COMPLETA
# ============================================================

def mostrar_factura(factura):

    print("\n")
    print("╔══════════════════════════════════════════════╗")
    print("║          TALLER MECÁNICO MELGAR             ║")
    print("║             FACTURA DE VENTA                ║")
    print("╚══════════════════════════════════════════════╝")


    print(f"\nFactura #: {factura['numero']}")

    print(f"Fecha: {factura['fecha']}")


    print("\nDATOS DEL CLIENTE")
    print("----------------------------------------------")

    print(f"Nombre : {factura['cliente']}")

    print(f"DPI/NIT: {factura['dpi']}")


    print("\nDATOS DEL VEHÍCULO")
    print("----------------------------------------------")

    print(f"Placa  : {factura['placa']}")

    print(f"Marca  : {factura['marca']}")

    print(f"Modelo : {factura['modelo']}")


    print("\nSERVICIOS")
    print("----------------------------------------------")


    for servicio in factura["servicios"]:

        print(
            f"{servicio['nombre']:<30}"
            f"Q{servicio['precio']:,.2f}"
        )


    print("----------------------------------------------")

    print(
        f"Subtotal: "
        f"Q{factura['subtotal']:,.2f}"
    )

    print(
        f"IVA 12% : "
        f"Q{factura['iva']:,.2f}"
    )

    print(
        f"Descuento: "
        f"Q{factura['descuento']:,.2f}"
    )

    print("----------------------------------------------")

    print(
        f"TOTAL: "
        f"Q{factura['total']:,.2f}"
    )


    print(f"\nMétodo de pago: {factura['metodo_pago']}")

    print(f"Estado: {factura['estado']}")

    print("\n==============================================")


# ============================================================
# MOSTRAR TODAS LAS FACTURAS
# ============================================================

def mostrar_facturas():

    if len(facturas) == 0:

        print("\n❌ No existen facturas registradas.")

        return


    print("\n==============================================")
    print("              LISTADO DE FACTURAS")
    print("==============================================")


    for factura in facturas:

        print(
            f"Factura #{factura['numero']} | "
            f"Cliente: {factura['cliente']} | "
            f"Placa: {factura['placa']} | "
            f"Total: Q{factura['total']:,.2f} | "
            f"Estado: {factura['estado']}"
        )


# ============================================================
# BUSCAR FACTURA
# ============================================================

def buscar_factura():

    try:

        numero = int(
            input("\nIngrese número de factura: ")
        )

    except ValueError:

        print("\n❌ Número inválido.")

        return


    for factura in facturas:

        if factura["numero"] == numero:

            mostrar_factura(factura)

            return


    print("\n❌ Factura no encontrada.")


# ============================================================
# ANULAR FACTURA
# ============================================================

def anular_factura():

    try:

        numero = int(
            input("\nIngrese número de factura: ")
        )

    except ValueError:

        print("\n❌ Número inválido.")

        return


    for factura in facturas:

        if factura["numero"] == numero:

            if factura["estado"] == "ANULADA":

                print(
                    "\n⚠️ Esta factura ya está anulada."
                )

                return


            confirmar = input(
                "¿Desea anular esta factura? (S/N): "
            ).upper()


            if confirmar == "S":

                factura["estado"] = "ANULADA"

                print(
                    "\n✅ Factura anulada correctamente."
                )

            else:

                print(
                    "\nOperación cancelada."
                )

            return


    print("\n❌ Factura no encontrada.")


# ============================================================
# MENÚ DE FACTURACIÓN
# ============================================================

def menu_facturacion():

    while True:

        print("\n")

        print(
            "╔════════════════════════════════════════════╗"
        )

        print(
            "║           SISTEMA DE FACTURACIÓN           ║"
        )

        print(
            "╠════════════════════════════════════════════╣"
        )

        print(
            "║ 1. Crear factura                           ║"
        )

        print(
            "║ 2. Mostrar facturas                        ║"
        )

        print(
            "║ 3. Buscar factura                          ║"
        )

        print(
            "║ 4. Anular factura                          ║"
        )

        print(
            "║ 5. Regresar                                ║"
        )

        print(
            "╚════════════════════════════════════════════╝"
        )


        opcion = input(
            "Seleccione una opción: "
        )


        if opcion == "1":

            crear_factura()


        elif opcion == "2":

            mostrar_facturas()


        elif opcion == "3":

            buscar_factura()


        elif opcion == "4":

            anular_factura()


        elif opcion == "5":

            print(
                "\nRegresando al menú principal..."
            )

            break


        else:

            print("\n❌ Opción incorrecta.")


# ============================================================
# EJECUTAR MÓDULO
# ============================================================

if __name__ == "__main__":

    menu_facturacion()