# ============================================================
# TALLER MECÁNICO MELGAR
# MÓDULO 5 - SERVICIOS Y ÓRDENES DE TRABAJO
# ============================================================


# ============================================================
# LISTA DE ÓRDENES DE TRABAJO
# ============================================================

ordenes = []

# Número de orden que se asignará automáticamente
numero_orden = 1001


# ============================================================
# CATÁLOGO DE SERVICIOS
# ============================================================

servicios = {
    1: {
        "nombre": "Cambio de aceite",
        "precio": 350.00
    },

    2: {
        "nombre": "Afinación",
        "precio": 650.00
    },

    3: {
        "nombre": "Cambio de frenos",
        "precio": 900.00
    },

    4: {
        "nombre": "Alineación",
        "precio": 250.00
    },

    5: {
        "nombre": "Balanceo",
        "precio": 180.00
    },

    6: {
        "nombre": "Cambio de clutch",
        "precio": 2500.00
    },

    7: {
        "nombre": "Escaneo electrónico",
        "precio": 300.00
    },

    8: {
        "nombre": "Reparación de motor",
        "precio": 8500.00
    },

    9: {
        "nombre": "Reparación de transmisión",
        "precio": 6500.00
    }
}


# ============================================================
# MOSTRAR SERVICIOS
# ============================================================

def mostrar_servicios():

    print("\n==============================================")
    print("              CATÁLOGO DE SERVICIOS")
    print("==============================================")

    for codigo, servicio in servicios.items():

        print(
            f"{codigo}. "
            f"{servicio['nombre']:<30}"
            f"Q{servicio['precio']:,.2f}"
        )

    print("==============================================")


# ============================================================
# CREAR ORDEN DE TRABAJO
# ============================================================

def crear_orden():

    global numero_orden

    print("\n==============================================")
    print("          NUEVA ORDEN DE TRABAJO")
    print("==============================================")


    placa = input("Placa del vehículo: ").strip()

    if placa == "":
        print("\n❌ La placa no puede estar vacía.")
        return


    cliente = input("Nombre del cliente: ").strip()

    if cliente == "":
        print("\n❌ El nombre del cliente no puede estar vacío.")
        return


    mecanico = input("Nombre del mecánico encargado: ").strip()

    if mecanico == "":
        print("\n❌ Debe ingresar el nombre del mecánico.")
        return


    diagnostico = input("Diagnóstico inicial: ").strip()


    # Lista donde se guardarán los servicios seleccionados
    servicios_seleccionados = []

    subtotal = 0


    # ==========================================
    # SELECCIÓN DE SERVICIOS
    # ==========================================

    while True:

        mostrar_servicios()

        opcion = input(
            "\nSeleccione un servicio "
            "(0 para terminar): "
        )


        try:

            opcion = int(opcion)

        except ValueError:

            print("\n❌ Debe ingresar un número.")
            continue


        if opcion == 0:

            break


        if opcion not in servicios:

            print("\n❌ Servicio no válido.")
            continue


        servicio = servicios[opcion]


        servicios_seleccionados.append({
            "nombre": servicio["nombre"],
            "precio": servicio["precio"]
        })


        subtotal += servicio["precio"]


        print(
            f"\n✅ Agregado: {servicio['nombre']} "
            f"- Q{servicio['precio']:,.2f}"
        )


    # Verificar que se haya seleccionado algún servicio
    if len(servicios_seleccionados) == 0:

        print("\n❌ No se seleccionaron servicios.")
        return


    # ==========================================
    # CÁLCULOS
    # ==========================================

    iva = subtotal * 0.12


    # Descuento del 10% para servicios mayores
    # a Q5,000
    if subtotal >= 5000:

        descuento = subtotal * 0.10

    else:

        descuento = 0


    total = subtotal + iva - descuento


    # ==========================================
    # CREAR ORDEN
    # ==========================================

    nueva_orden = {

        "numero": numero_orden,

        "placa": placa,

        "cliente": cliente,

        "mecanico": mecanico,

        "diagnostico": diagnostico,

        "servicios": servicios_seleccionados,

        "subtotal": subtotal,

        "iva": iva,

        "descuento": descuento,

        "total": total,

        "estado": "Recibido"
    }


    ordenes.append(nueva_orden)


    print("\n==============================================")
    print("       ORDEN CREADA CORRECTAMENTE")
    print("==============================================")

    print(f"Número de orden: {numero_orden}")
    print(f"Total: Q{total:,.2f}")
    print("Estado: Recibido")


    numero_orden += 1


# ============================================================
# MOSTRAR UNA ORDEN
# ============================================================

def mostrar_orden(orden):

    print("\n==============================================")
    print("              ORDEN DE TRABAJO")
    print("==============================================")

    print(f"Número de orden : {orden['numero']}")
    print(f"Cliente         : {orden['cliente']}")
    print(f"Placa           : {orden['placa']}")
    print(f"Mecánico        : {orden['mecanico']}")
    print(f"Estado          : {orden['estado']}")

    print("\nDiagnóstico:")
    print(orden["diagnostico"])


    print("\nServicios realizados:")

    for servicio in orden["servicios"]:

        print(
            f"- {servicio['nombre']:<30}"
            f"Q{servicio['precio']:,.2f}"
        )


    print("----------------------------------------------")

    print(f"Subtotal   : Q{orden['subtotal']:,.2f}")
    print(f"IVA 12%    : Q{orden['iva']:,.2f}")
    print(f"Descuento  : Q{orden['descuento']:,.2f}")
    print(f"TOTAL      : Q{orden['total']:,.2f}")

    print("==============================================")


# ============================================================
# MOSTRAR TODAS LAS ÓRDENES
# ============================================================

def mostrar_ordenes():

    if len(ordenes) == 0:

        print("\n❌ No existen órdenes registradas.")
        return


    print("\n==============================================")
    print("             ÓRDENES DE TRABAJO")
    print("==============================================")


    for orden in ordenes:

        print(
            f"Orden #{orden['numero']} | "
            f"Cliente: {orden['cliente']} | "
            f"Placa: {orden['placa']} | "
            f"Estado: {orden['estado']} | "
            f"Total: Q{orden['total']:,.2f}"
        )


# ============================================================
# BUSCAR ORDEN
# ============================================================

def buscar_orden():

    try:

        numero = int(
            input("\nIngrese el número de orden: ")
        )

    except ValueError:

        print("\n❌ Número inválido.")
        return


    for orden in ordenes:

        if orden["numero"] == numero:

            mostrar_orden(orden)
            return


    print("\n❌ Orden no encontrada.")


# ============================================================
# CAMBIAR ESTADO
# ============================================================

def cambiar_estado():

    try:

        numero = int(
            input("\nNúmero de orden: ")
        )

    except ValueError:

        print("\n❌ Número inválido.")
        return


    for orden in ordenes:

        if orden["numero"] == numero:

            print("\nEstados disponibles:")

            print("1. Recibido")
            print("2. En reparación")
            print("3. Listo")
            print("4. Entregado")


            opcion = input(
                "\nSeleccione el nuevo estado: "
            )


            estados = {
                "1": "Recibido",
                "2": "En reparación",
                "3": "Listo",
                "4": "Entregado"
            }


            if opcion in estados:

                orden["estado"] = estados[opcion]

                print(
                    f"\n✅ Estado actualizado: "
                    f"{orden['estado']}"
                )

            else:

                print("\n❌ Estado inválido.")

            return


    print("\n❌ Orden no encontrada.")


# ============================================================
# MENÚ DE SERVICIOS
# ============================================================

def menu_servicios():

    while True:

        print("\n")
        print("╔════════════════════════════════════════════╗")
        print("║       GESTIÓN DE SERVICIOS                 ║")
        print("╠════════════════════════════════════════════╣")
        print("║ 1. Nueva orden de trabajo                  ║")
        print("║ 2. Mostrar órdenes                         ║")
        print("║ 3. Buscar orden                             ║")
        print("║ 4. Cambiar estado                           ║")
        print("║ 5. Mostrar catálogo                         ║")
        print("║ 6. Regresar                                 ║")
        print("╚════════════════════════════════════════════╝")


        opcion = input(
            "Seleccione una opción: "
        )


        if opcion == "1":

            crear_orden()


        elif opcion == "2":

            mostrar_ordenes()


        elif opcion == "3":

            buscar_orden()


        elif opcion == "4":

            cambiar_estado()


        elif opcion == "5":

            mostrar_servicios()


        elif opcion == "6":

            print("\nRegresando al menú principal...")
            break


        else:

            print("\n❌ Opción incorrecta.")


# ============================================================
# EJECUTAR MÓDULO
# ============================================================

if __name__ == "__main__":

    menu_servicios()