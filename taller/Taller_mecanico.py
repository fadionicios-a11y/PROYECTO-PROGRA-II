# ==========================================================
# SISTEMA PROFESIONAL DE GESTIÓN
# TALLER MECÁNICO MELGAR
# MÓDULOS 1 AL 7
# ==========================================================


# ==========================================================
# BASE DE DATOS EN MEMORIA
# ==========================================================

clientes = []
vehiculos = []
servicios = []
diagnosticos = []
inventario = []
facturas = []

MAX_CLIENTES = 100
MAX_VEHICULOS = 100
MAX_SERVICIOS = 100
MAX_DIAGNOSTICOS = 100
MAX_INVENTARIO = 100
MAX_FACTURAS = 100


# ==========================================================
# MÓDULO 1 - LOGIN
# ==========================================================

def login():

    usuario_correcto = "admin"
    password_correcta = "12345"

    for intento in range(1, 4):

        print("\n=============================================")
        print("              INICIO DE SESIÓN")
        print("=============================================")

        usuario = input("USUARIO: ")
        password = input("CONTRASEÑA: ")

        if usuario == usuario_correcto and password == password_correcta:

            print("\n=============================================")
            print("       INICIO DE SESIÓN EXITOSO")
            print("=============================================")
            print("Bienvenido al sistema.")

            return True

        print("\nUsuario o contraseña incorrectos.")
        print(f"Intento {intento} de 3.")

    return False


# ==========================================================
# MÓDULO 2 - CLIENTES
# ==========================================================

class Cliente:

    def __init__(
        self,
        codigo,
        nombre,
        dpi,
        telefono,
        direccion
    ):
        self.codigo = codigo
        self.nombre = nombre
        self.dpi = dpi
        self.telefono = telefono
        self.direccion = direccion


def registrar_cliente():

    if len(clientes) >= MAX_CLIENTES:
        print("\nNo hay espacio para más clientes.")
        return

    print("\n=========================================")
    print("          REGISTRO DE CLIENTE")
    print("=========================================")

    try:
        codigo = int(input("Código: "))
    except ValueError:
        print("\nEl código debe ser numérico.")
        return

    for cliente in clientes:

        if cliente.codigo == codigo:
            print("\nYa existe un cliente con ese código.")
            return

    nombre = input("Nombre completo: ").strip()
    dpi = input("DPI: ").strip()
    telefono = input("Teléfono: ").strip()
    direccion = input("Dirección: ").strip()

    if nombre == "":
        print("\nEl nombre no puede estar vacío.")
        return

    cliente = Cliente(
        codigo,
        nombre,
        dpi,
        telefono,
        direccion
    )

    clientes.append(cliente)

    print("\nCliente registrado correctamente.")


def mostrar_clientes():

    if len(clientes) == 0:
        print("\nNo existen clientes registrados.")
        return

    print("\n=========================================")
    print("          CLIENTES REGISTRADOS")
    print("=========================================")

    for i, cliente in enumerate(clientes, start=1):

        print(f"\nCliente #{i}")
        print("-----------------------------------------")
        print(f"Código     : {cliente.codigo}")
        print(f"Nombre     : {cliente.nombre}")
        print(f"DPI        : {cliente.dpi}")
        print(f"Teléfono   : {cliente.telefono}")
        print(f"Dirección  : {cliente.direccion}")


def buscar_cliente():

    if len(clientes) == 0:
        print("\nNo existen clientes registrados.")
        return None

    try:
        codigo = int(
            input("\nIngrese el código del cliente: ")
        )
    except ValueError:
        print("\nEl código debe ser numérico.")
        return None

    for cliente in clientes:

        if cliente.codigo == codigo:

            print("\n=========================================")
            print("          CLIENTE ENCONTRADO")
            print("=========================================")

            print(f"Código     : {cliente.codigo}")
            print(f"Nombre     : {cliente.nombre}")
            print(f"DPI        : {cliente.dpi}")
            print(f"Teléfono   : {cliente.telefono}")
            print(f"Dirección  : {cliente.direccion}")

            return cliente

    print("\nCliente no encontrado.")

    return None


def menu_clientes():

    while True:

        print("\n=========================================")
        print("       GESTIÓN DE CLIENTES")
        print("=========================================")
        print("1. Registrar Cliente")
        print("2. Mostrar Clientes")
        print("3. Buscar Cliente")
        print("4. Regresar")

        try:
            opcion = int(input("\nSeleccione: "))
        except ValueError:
            print("\nDebe ingresar un número.")
            continue

        if opcion == 1:

            registrar_cliente()

        elif opcion == 2:

            mostrar_clientes()

        elif opcion == 3:

            buscar_cliente()

        elif opcion == 4:

            break

        else:

            print("\nOpción incorrecta.")


# ==========================================================
# MÓDULO 3 - VEHÍCULOS
# ==========================================================

class Vehiculo:

    def __init__(
        self,
        codigo,
        cliente_codigo,
        placa,
        marca,
        modelo,
        anio,
        color
    ):
        self.codigo = codigo
        self.cliente_codigo = cliente_codigo
        self.placa = placa
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color


def registrar_vehiculo():

    if len(vehiculos) >= MAX_VEHICULOS:

        print("\nNo hay espacio para más vehículos.")
        return

    if len(clientes) == 0:

        print("\nPrimero debe registrar un cliente.")
        return

    print("\n=========================================")
    print("          REGISTRO DE VEHÍCULO")
    print("=========================================")

    try:

        codigo_cliente = int(
            input("Código del cliente propietario: ")
        )

    except ValueError:

        print("\nEl código debe ser numérico.")
        return

    cliente_encontrado = None

    for cliente in clientes:

        if cliente.codigo == codigo_cliente:

            cliente_encontrado = cliente
            break

    if cliente_encontrado is None:

        print("\nCliente no encontrado.")
        return

    codigo = len(vehiculos) + 1

    placa = input("Placa: ").strip()
    marca = input("Marca: ").strip()
    modelo = input("Modelo: ").strip()

    try:

        anio = int(input("Año: "))

    except ValueError:

        print("\nEl año debe ser numérico.")
        return

    color = input("Color: ").strip()

    vehiculo = Vehiculo(
        codigo,
        codigo_cliente,
        placa,
        marca,
        modelo,
        anio,
        color
    )

    vehiculos.append(vehiculo)

    print("\nVehículo registrado correctamente.")


def mostrar_vehiculos():

    if len(vehiculos) == 0:

        print("\nNo existen vehículos registrados.")
        return

    print("\n=========================================")
    print("          VEHÍCULOS REGISTRADOS")
    print("=========================================")

    for vehiculo in vehiculos:

        nombre_cliente = "Desconocido"

        for cliente in clientes:

            if cliente.codigo == vehiculo.cliente_codigo:

                nombre_cliente = cliente.nombre
                break

        print("\n-----------------------------------------")
        print(f"Código       : {vehiculo.codigo}")
        print(f"Propietario  : {nombre_cliente}")
        print(f"Placa        : {vehiculo.placa}")
        print(f"Marca        : {vehiculo.marca}")
        print(f"Modelo       : {vehiculo.modelo}")
        print(f"Año          : {vehiculo.anio}")
        print(f"Color        : {vehiculo.color}")


def menu_vehiculos():

    while True:

        print("\n=========================================")
        print("        GESTIÓN DE VEHÍCULOS")
        print("=========================================")
        print("1. Registrar Vehículo")
        print("2. Mostrar Vehículos")
        print("3. Regresar")

        try:

            opcion = int(input("\nSeleccione: "))

        except ValueError:

            print("\nDebe ingresar un número.")
            continue

        if opcion == 1:

            registrar_vehiculo()

        elif opcion == 2:

            mostrar_vehiculos()

        elif opcion == 3:

            break

        else:

            print("\nOpción incorrecta.")


# ==========================================================
# MÓDULO 4 - SERVICIOS
# ==========================================================

class Servicio:

    def __init__(
        self,
        codigo,
        nombre,
        descripcion,
        precio
    ):
        self.codigo = codigo
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio


# Servicios predeterminados del taller

servicios_iniciales = [

    Servicio(
        1,
        "Cambio de aceite",
        "Cambio de aceite y revisión básica",
        350.00
    ),

    Servicio(
        2,
        "Alineación",
        "Alineación de dirección",
        250.00
    ),

    Servicio(
        3,
        "Balanceo",
        "Balanceo de ruedas",
        200.00
    ),

    Servicio(
        4,
        "Diagnóstico computarizado",
        "Escaneo electrónico del vehículo",
        300.00
    ),

    Servicio(
        5,
        "Cambio de pastillas de freno",
        "Cambio de pastillas delanteras o traseras",
        450.00
    ),

    Servicio(
        6,
        "Servicio de frenos",
        "Revisión y mantenimiento del sistema de frenos",
        600.00
    ),

    Servicio(
        7,
        "Afinación del motor",
        "Servicio general de afinación",
        500.00
    ),

    Servicio(
        8,
        "Cambio de filtro de aire",
        "Reemplazo de filtro de aire",
        100.00
    ),

    Servicio(
        9,
        "Cambio de filtro de combustible",
        "Reemplazo de filtro de combustible",
        175.00
    ),

    Servicio(
        10,
        "Cambio de batería",
        "Instalación y revisión de batería",
        150.00
    ),

    Servicio(
        11,
        "Cambio de bujías",
        "Reemplazo de bujías",
        300.00
    ),

    Servicio(
        12,
        "Revisión general",
        "Inspección general del vehículo",
        200.00
    )

]


servicios.extend(servicios_iniciales)


def mostrar_servicios():

    if len(servicios) == 0:

        print("\nNo existen servicios registrados.")
        return

    print("\n=========================================")
    print("          SERVICIOS DEL TALLER")
    print("=========================================")

    for servicio in servicios:

        print(
            f"{servicio.codigo:2}. "
            f"{servicio.nombre:<35} "
            f"Q{servicio.precio:,.2f}"
        )


def registrar_servicio():

    print("\n=========================================")
    print("       AGREGAR NUEVO SERVICIO")
    print("=========================================")

    codigo = len(servicios) + 1

    nombre = input("Nombre del servicio: ").strip()

    descripcion = input(
        "Descripción: "
    ).strip()

    try:

        precio = float(
            input("Precio en Q: ")
        )

    except ValueError:

        print("\nEl precio debe ser numérico.")
        return

    if precio < 0:

        print("\nEl precio no puede ser negativo.")
        return

    servicio = Servicio(
        codigo,
        nombre,
        descripcion,
        precio
    )

    servicios.append(servicio)

    print("\nServicio agregado correctamente.")


def menu_servicios():

    while True:

        print("\n=========================================")
        print("          GESTIÓN DE SERVICIOS")
        print("=========================================")
        print("1. Ver servicios y precios")
        print("2. Agregar servicio")
        print("3. Regresar")

        try:

            opcion = int(
                input("\nSeleccione: ")
            )

        except ValueError:

            print("\nDebe ingresar un número.")
            continue

        if opcion == 1:

            mostrar_servicios()

        elif opcion == 2:

            registrar_servicio()

        elif opcion == 3:

            break

        else:

            print("\nOpción incorrecta.")


# ==========================================================
# MÓDULO 5 - DIAGNÓSTICO
# ==========================================================

class Diagnostico:

    def __init__(
        self,
        codigo,
        vehiculo_codigo,
        descripcion,
        observaciones,
        estado
    ):
        self.codigo = codigo
        self.vehiculo_codigo = vehiculo_codigo
        self.descripcion = descripcion
        self.observaciones = observaciones
        self.estado = estado


def registrar_diagnostico():

    if len(vehiculos) == 0:

        print("\nPrimero debe registrar un vehículo.")
        return

    print("\n=========================================")
    print("        REGISTRO DE DIAGNÓSTICO")
    print("=========================================")

    try:

        codigo_vehiculo = int(
            input("Código del vehículo: ")
        )

    except ValueError:

        print("\nEl código debe ser numérico.")
        return

    vehiculo_encontrado = None

    for vehiculo in vehiculos:

        if vehiculo.codigo == codigo_vehiculo:

            vehiculo_encontrado = vehiculo
            break

    if vehiculo_encontrado is None:

        print("\nVehículo no encontrado.")
        return

    codigo = len(diagnosticos) + 1

    descripcion = input(
        "Problema encontrado: "
    ).strip()

    observaciones = input(
        "Observaciones del mecánico: "
    ).strip()

    print("\n=========================================")
    print("ESTADO DEL VEHÍCULO")
    print("=========================================")
    print("1. Pendiente")
    print("2. En reparación")
    print("3. Reparado")
    print("4. Entregado")

    try:

        opcion = int(
            input("Seleccione: ")
        )

    except ValueError:

        print("\nOpción inválida.")
        return

    estados = {
        1: "Pendiente",
        2: "En reparación",
        3: "Reparado",
        4: "Entregado"
    }

    if opcion not in estados:

        print("\nOpción inválida.")
        return

    diagnostico = Diagnostico(
        codigo,
        codigo_vehiculo,
        descripcion,
        observaciones,
        estados[opcion]
    )

    diagnosticos.append(diagnostico)

    print("\nDiagnóstico registrado correctamente.")


def mostrar_diagnosticos():

    if len(diagnosticos) == 0:

        print("\nNo existen diagnósticos registrados.")
        return

    print("\n=========================================")
    print("             DIAGNÓSTICOS")
    print("=========================================")

    for diagnostico in diagnosticos:

        print("\n-----------------------------------------")
        print(f"Código        : {diagnostico.codigo}")
        print(f"Vehículo      : {diagnostico.vehiculo_codigo}")
        print(f"Problema      : {diagnostico.descripcion}")
        print(f"Observaciones : {diagnostico.observaciones}")
        print(f"Estado        : {diagnostico.estado}")


def menu_diagnostico():

    while True:

        print("\n=========================================")
        print("        GESTIÓN DE DIAGNÓSTICO")
        print("=========================================")
        print("1. Registrar Diagnóstico")
        print("2. Mostrar Diagnósticos")
        print("3. Regresar")

        try:

            opcion = int(
                input("\nSeleccione: ")
            )

        except ValueError:

            print("\nDebe ingresar un número.")
            continue

        if opcion == 1:

            registrar_diagnostico()

        elif opcion == 2:

            mostrar_diagnosticos()

        elif opcion == 3:

            break

        else:

            print("\nOpción incorrecta.")


# ==========================================================
# MÓDULO 6 - INVENTARIO
# ==========================================================

class Producto:

    def __init__(
        self,
        codigo,
        nombre,
        categoria,
        cantidad,
        precio
    ):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.cantidad = cantidad
        self.precio = precio


# Inventario inicial del taller

productos_iniciales = [

    Producto(1, "Aceite 5W-30", "Aceites", 20, 85.00),
    Producto(2, "Aceite 10W-40", "Aceites", 20, 75.00),
    Producto(3, "Aceite 20W-50", "Aceites", 15, 65.00),

    Producto(4, "Filtro de aceite", "Filtros", 25, 45.00),
    Producto(5, "Filtro de aire", "Filtros", 20, 80.00),
    Producto(6, "Filtro de combustible", "Filtros", 15, 95.00),
    Producto(7, "Filtro de cabina", "Filtros", 15, 70.00),

    Producto(8, "Pastillas de freno delanteras", "Frenos", 10, 350.00),
    Producto(9, "Pastillas de freno traseras", "Frenos", 10, 300.00),
    Producto(10, "Líquido de frenos", "Frenos", 15, 55.00),

    Producto(11, "Bujías", "Motor", 40, 45.00),
    Producto(12, "Correa de distribución", "Motor", 8, 450.00),
    Producto(13, "Correa auxiliar", "Motor", 10, 250.00),

    Producto(14, "Refrigerante", "Refrigeración", 20, 60.00),
    Producto(15, "Agua destilada", "Refrigeración", 20, 20.00),

    Producto(16, "Batería 12V", "Eléctrico", 8, 850.00),
    Producto(17, "Bombilla H4", "Eléctrico", 20, 45.00),

    Producto(18, "Limpiador de frenos", "Limpieza", 15, 45.00),
    Producto(19, "Desengrasante", "Limpieza", 15, 40.00)

]


inventario.extend(productos_iniciales)


def mostrar_inventario():

    if len(inventario) == 0:

        print("\nEl inventario está vacío.")
        return

    print("\n==============================================")
    print("          INVENTARIO DEL TALLER")
    print("==============================================")

    for producto in inventario:

        print(
            f"{producto.codigo:2}. "
            f"{producto.nombre:<32} "
            f"Cantidad: {producto.cantidad:<3} "
            f"Q{producto.precio:,.2f}"
        )


def agregar_producto():

    if len(inventario) >= MAX_INVENTARIO:

        print("\nNo hay espacio para más productos.")
        return

    print("\n=========================================")
    print("          AGREGAR REPUESTO")
    print("=========================================")

    codigo = len(inventario) + 1

    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()

    try:

        cantidad = int(
            input("Cantidad: ")
        )

        precio = float(
            input("Precio unitario en Q: ")
        )

    except ValueError:

        print("\nCantidad o precio inválido.")
        return

    if cantidad < 0 or precio < 0:

        print("\nLos valores no pueden ser negativos.")
        return

    producto = Producto(
        codigo,
        nombre,
        categoria,
        cantidad,
        precio
    )

    inventario.append(producto)

    print("\nRepuesto agregado correctamente.")


def buscar_producto():

    if len(inventario) == 0:

        print("\nEl inventario está vacío.")
        return

    nombre = input(
        "\nIngrese el nombre del repuesto: "
    ).lower()

    encontrado = False

    for producto in inventario:

        if nombre in producto.nombre.lower():

            print("\n-----------------------------------------")
            print(f"Código    : {producto.codigo}")
            print(f"Producto  : {producto.nombre}")
            print(f"Categoría : {producto.categoria}")
            print(f"Cantidad  : {producto.cantidad}")
            print(f"Precio    : Q{producto.precio:,.2f}")

            encontrado = True

    if not encontrado:

        print("\nProducto no encontrado.")


def menu_inventario():

    while True:

        print("\n=========================================")
        print("          GESTIÓN DE INVENTARIO")
        print("=========================================")
        print("1. Ver Inventario")
        print("2. Agregar Repuesto")
        print("3. Buscar Repuesto")
        print("4. Regresar")

        try:

            opcion = int(
                input("\nSeleccione: ")
            )

        except ValueError:

            print("\nDebe ingresar un número.")
            continue

        if opcion == 1:

            mostrar_inventario()

        elif opcion == 2:

            agregar_producto()

        elif opcion == 3:

            buscar_producto()

        elif opcion == 4:

            break

        else:

            print("\nOpción incorrecta.")


# ==========================================================
# MÓDULO 7 - FACTURACIÓN
# ==========================================================

class Factura:

    def __init__(
        self,
        codigo,
        cliente_codigo,
        vehiculo_codigo,
        servicio,
        total
    ):
        self.codigo = codigo
        self.cliente_codigo = cliente_codigo
        self.vehiculo_codigo = vehiculo_codigo
        self.servicio = servicio
        self.total = total


def crear_factura():

    if len(clientes) == 0:

        print("\nPrimero debe registrar un cliente.")
        return

    if len(vehiculos) == 0:

        print("\nPrimero debe registrar un vehículo.")
        return

    print("\n=========================================")
    print("          GENERAR FACTURA")
    print("=========================================")

    try:

        codigo_cliente = int(
            input("Código del cliente: ")
        )

    except ValueError:

        print("\nEl código debe ser numérico.")
        return

    cliente_encontrado = None

    for cliente in clientes:

        if cliente.codigo == codigo_cliente:

            cliente_encontrado = cliente
            break

    if cliente_encontrado is None:

        print("\nCliente no encontrado.")
        return

    vehiculos_cliente = []

    for vehiculo in vehiculos:

        if vehiculo.cliente_codigo == codigo_cliente:

            vehiculos_cliente.append(vehiculo)

    if len(vehiculos_cliente) == 0:

        print("\nEl cliente no tiene vehículos registrados.")
        return

    print("\nVehículos del cliente:")

    for vehiculo in vehiculos_cliente:

        print(
            f"{vehiculo.codigo}. "
            f"{vehiculo.marca} "
            f"{vehiculo.modelo} "
            f"- Placa: {vehiculo.placa}"
        )

    try:

        codigo_vehiculo = int(
            input("\nCódigo del vehículo: ")
        )

    except ValueError:

        print("\nCódigo inválido.")
        return

    vehiculo_encontrado = None

    for vehiculo in vehiculos_cliente:

        if vehiculo.codigo == codigo_vehiculo:

            vehiculo_encontrado = vehiculo
            break

    if vehiculo_encontrado is None:

        print("\nVehículo no encontrado.")
        return

    # Mostrar servicios
    print("\n=========================================")
    print("       SELECCIONE EL SERVICIO")
    print("=========================================")

    mostrar_servicios()

    try:

        codigo_servicio = int(
            input("\nCódigo del servicio: ")
        )

    except ValueError:

        print("\nCódigo inválido.")
        return

    servicio_encontrado = None

    for servicio in servicios:

        if servicio.codigo == codigo_servicio:

            servicio_encontrado = servicio
            break

    if servicio_encontrado is None:

        print("\nServicio no encontrado.")
        return

    # Preguntar si utiliza repuesto
    print("\n¿Desea agregar un repuesto?")
    print("1. Sí")
    print("2. No")

    try:

        agregar = int(
            input("Seleccione: ")
        )

    except ValueError:

        print("\nOpción inválida.")
        return

    total = servicio_encontrado.precio
    repuesto_texto = "Sin repuesto"

    if agregar == 1:

        mostrar_inventario()

        try:

            codigo_producto = int(
                input("\nCódigo del repuesto: ")
            )

        except ValueError:

            print("\nCódigo inválido.")
            return

        producto_encontrado = None

        for producto in inventario:

            if producto.codigo == codigo_producto:

                producto_encontrado = producto
                break

        if producto_encontrado is None:

            print("\nRepuesto no encontrado.")
            return

        if producto_encontrado.cantidad <= 0:

            print("\nNo hay existencias de ese repuesto.")
            return

        producto_encontrado.cantidad -= 1

        total += producto_encontrado.precio

        repuesto_texto = producto_encontrado.nombre

    elif agregar != 2:

        print("\nOpción inválida.")
        return

    codigo_factura = len(facturas) + 1

    factura = Factura(
        codigo_factura,
        codigo_cliente,
        codigo_vehiculo,
        servicio_encontrado.nombre,
        total
    )

    facturas.append(factura)

    print("\n=========================================")
    print("             FACTURA")
    print("=========================================")

    print(f"Factura       : {codigo_factura}")
    print(f"Cliente       : {cliente_encontrado.nombre}")
    print(f"Vehículo      : {vehiculo_encontrado.marca} "
          f"{vehiculo_encontrado.modelo}")
    print(f"Placa         : {vehiculo_encontrado.placa}")

    print("-----------------------------------------")

    print(
        f"Servicio      : {servicio_encontrado.nombre}"
    )

    print(
        f"Precio servicio: Q{servicio_encontrado.precio:,.2f}"
    )

    print(
        f"Repuesto      : {repuesto_texto}"
    )

    print("-----------------------------------------")

    print(f"TOTAL A PAGAR : Q{total:,.2f}")

    print("=========================================")
    print("       FACTURA GENERADA CORRECTAMENTE")
    print("=========================================")


def mostrar_facturas():

    if len(facturas) == 0:

        print("\nNo existen facturas registradas.")
        return

    print("\n=========================================")
    print("             FACTURAS")
    print("=========================================")

    for factura in facturas:

        nombre_cliente = "Desconocido"
        vehiculo_texto = "Desconocido"

        for cliente in clientes:

            if cliente.codigo == factura.cliente_codigo:

                nombre_cliente = cliente.nombre
                break

        for vehiculo in vehiculos:

            if vehiculo.codigo == factura.vehiculo_codigo:

                vehiculo_texto = (
                    f"{vehiculo.marca} "
                    f"{vehiculo.modelo} "
                    f"({vehiculo.placa})"
                )

                break

        print("\n-----------------------------------------")
        print(f"Factura       : {factura.codigo}")
        print(f"Cliente       : {nombre_cliente}")
        print(f"Vehículo      : {vehiculo_texto}")
        print(f"Servicio      : {factura.servicio}")
        print(f"Total         : Q{factura.total:,.2f}")


def menu_facturacion():

    while True:

        print("\n=========================================")
        print("          GESTIÓN DE FACTURACIÓN")
        print("=========================================")
        print("1. Generar Factura")
        print("2. Mostrar Facturas")
        print("3. Regresar")

        try:

            opcion = int(
                input("\nSeleccione: ")
            )

        except ValueError:

            print("\nDebe ingresar un número.")
            continue

        if opcion == 1:

            crear_factura()

        elif opcion == 2:

            mostrar_facturas()

        elif opcion == 3:

            break

        else:

            print("\nOpción incorrecta.")


# ==========================================================
# MÓDULO 7 - REPORTES
# ==========================================================

def reportes():

    while True:

        print("\n=========================================")
        print("             REPORTES")
        print("=========================================")
        print("1. Reporte de Clientes")
        print("2. Reporte de Vehículos")
        print("3. Reporte de Servicios")
        print("4. Reporte de Diagnósticos")
        print("5. Reporte de Inventario")
        print("6. Reporte de Facturas")
        print("7. Resumen General")
        print("8. Regresar")

        try:

            opcion = int(
                input("\nSeleccione: ")
            )

        except ValueError:

            print("\nDebe ingresar un número.")
            continue

        if opcion == 1:

            mostrar_clientes()

        elif opcion == 2:

            mostrar_vehiculos()

        elif opcion == 3:

            mostrar_servicios()

        elif opcion == 4:

            mostrar_diagnosticos()

        elif opcion == 5:

            mostrar_inventario()

        elif opcion == 6:

            mostrar_facturas()

        elif opcion == 7:

            print("\n=========================================")
            print("          RESUMEN GENERAL")
            print("=========================================")

            print(
                f"Clientes registrados     : {len(clientes)}"
            )

            print(
                f"Vehículos registrados    : {len(vehiculos)}"
            )

            print(
                f"Servicios disponibles    : {len(servicios)}"
            )

            print(
                f"Diagnósticos registrados : {len(diagnosticos)}"
            )

            print(
                f"Productos en inventario  : {len(inventario)}"
            )

            print(
                f"Facturas generadas       : {len(facturas)}"
            )

            total_facturado = 0

            for factura in facturas:

                total_facturado += factura.total

            print(
                f"Total facturado          : "
                f"Q{total_facturado:,.2f}"
            )

        elif opcion == 8:

            break

        else:

            print("\nOpción incorrecta.")


# ==========================================================
# MENÚ PRINCIPAL
# ==========================================================

def menu_principal():

    while True:

        print("\n=========================================")
        print("           MENÚ PRINCIPAL")
        print("=========================================")
        print("1. Gestión de Clientes")
        print("2. Registrar Vehículo")
        print("3. Servicios")
        print("4. Diagnóstico")
        print("5. Inventario")
        print("6. Facturación")
        print("7. Reportes")
        print("8. Salir")
        print("=========================================")

        try:

            opcion = int(
                input("Seleccione una opción: ")
            )

        except ValueError:

            print("\nDebe ingresar un número.")
            continue

        if opcion == 1:

            menu_clientes()

        elif opcion == 2:

            menu_vehiculos()

        elif opcion == 3:

            menu_servicios()

        elif opcion == 4:

            menu_diagnostico()

        elif opcion == 5:

            menu_inventario()

        elif opcion == 6:

            menu_facturacion()

        elif opcion == 7:

            reportes()

        elif opcion == 8:

            print("\n=========================================")
            print("    GRACIAS POR UTILIZAR EL SISTEMA")
            print("       TALLER MECÁNICO MELGAR")
            print("=========================================")

            break

        else:

            print("\nOpción inválida.")


# ==========================================================
# FUNCIÓN PRINCIPAL
# ==========================================================

def main():

    print("=============================================")
    print("       TALLER MECÁNICO MELGAR")
    print("  Sistema Profesional de Gestión v1.0")
    print("=============================================")

    if login():

        menu_principal()

    else:

        print("\n=========================================")
        print("           ACCESO DENEGADO")
        print("=========================================")


# ==========================================================
# EJECUCIÓN
# ==========================================================

if __name__ == "__main__":

    main()