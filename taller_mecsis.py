# ==========================================================
# SISTEMA PROFESIONAL DE GESTIÓN
# TALLER MECÁNICO MELGAR
# MÓDULOS 1, 2 Y 3
# ==========================================================


# ==========================================================
# MÓDULO 2 Y 3 - ESTRUCTURA DE CLIENTE
# ==========================================================

class Cliente:
    """
    Estructura que almacena los datos de un cliente.
    """

    def __init__(
        self,
        codigo=0,
        nombre="",
        dpi="",
        telefono="",
        direccion=""
    ):
        self.codigo = codigo
        self.nombre = nombre
        self.dpi = dpi
        self.telefono = telefono
        self.direccion = direccion


# Cantidad máxima de clientes
MAX_CLIENTES = 100

# Base de datos de clientes en memoria
clientes = []


# ==========================================================
# MÓDULO 1 - LOGIN
# ==========================================================

def login():
    """
    Permite al usuario iniciar sesión.
    Tiene un máximo de 3 intentos.
    """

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

        else:

            print("\nUsuario o contraseña incorrectos.")
            print(f"Intento {intento} de 3.")

    return False


# ==========================================================
# MÓDULO 3 - REGISTRAR CLIENTE
# ==========================================================

def registrar_cliente():
    """
    Registra un nuevo cliente.
    """

    if len(clientes) >= MAX_CLIENTES:

        print("\n=========================================")
        print("No hay espacio para más clientes.")
        print("=========================================")

        return

    print("\n=========================================")
    print("          REGISTRO DE CLIENTE")
    print("=========================================")

    # Código del cliente
    try:

        codigo = int(input("Código: "))

    except ValueError:

        print("\nEl código debe ser un número.")
        return

    # Verificar que el código no exista
    for cliente in clientes:

        if cliente.codigo == codigo:

            print("\nYa existe un cliente con ese código.")
            return

    # Datos del cliente
    nombre = input("Nombre: ").strip()
    dpi = input("DPI: ").strip()
    telefono = input("Teléfono: ").strip()
    direccion = input("Dirección: ").strip()

    # Validar nombre
    if nombre == "":

        print("\nEl nombre no puede estar vacío.")
        return

    # Crear cliente
    nuevo_cliente = Cliente(
        codigo,
        nombre,
        dpi,
        telefono,
        direccion
    )

    # Guardar cliente
    clientes.append(nuevo_cliente)

    print("\n=========================================")
    print("   CLIENTE REGISTRADO CORRECTAMENTE")
    print("=========================================")


# ==========================================================
# MÓDULO 3 - MOSTRAR CLIENTES
# ==========================================================

def mostrar_clientes():
    """
    Muestra todos los clientes registrados.
    """

    if len(clientes) == 0:

        print("\n=========================================")
        print("No existen clientes registrados.")
        print("=========================================")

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
        print("-----------------------------------------")


# ==========================================================
# MÓDULO 3 - BUSCAR CLIENTE
# ==========================================================

def buscar_cliente():
    """
    Busca un cliente utilizando su código.
    """

    if len(clientes) == 0:

        print("\nNo existen clientes registrados.")
        return

    print("\n=========================================")
    print("           BUSCAR CLIENTE")
    print("=========================================")

    try:

        codigo = int(input("Ingrese el código del cliente: "))

    except ValueError:

        print("\nEl código debe ser un número.")
        return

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

            print("=========================================")

            return

    print("\nCliente no encontrado.")


# ==========================================================
# MÓDULO 3 - MENÚ DE CLIENTES
# ==========================================================

def menu_clientes():
    """
    Menú para administrar los clientes.
    """

    while True:

        print("\n=========================================")
        print("       GESTIÓN DE CLIENTES")
        print("=========================================")

        print("1. Registrar Cliente")
        print("2. Mostrar Clientes")
        print("3. Buscar Cliente")
        print("4. Regresar")

        print("=========================================")

        try:

            opcion = int(input("Seleccione: "))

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

            print("\nRegresando al menú principal...")
            break

        else:

            print("\nOpción incorrecta.")


# ==========================================================
# MÓDULO 1 - MENÚ PRINCIPAL
# ==========================================================

def menu_principal():
    """
    Menú principal del sistema.
    """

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

            opcion = int(input("Seleccione una opción: "))

        except ValueError:

            print("\nDebe ingresar un número.")
            continue

        # Gestión de clientes
        if opcion == 1:

            menu_clientes()

        # Vehículos
        elif opcion == 2:

            print("\n=========================================")
            print("       MÓDULO DE VEHÍCULOS")
            print("=========================================")
            print("Módulo próximamente disponible.")

        # Servicios
        elif opcion == 3:

            print("\n=========================================")
            print("          MÓDULO DE SERVICIOS")
            print("=========================================")
            print("Módulo próximamente disponible.")

        # Diagnóstico
        elif opcion == 4:

            print("\n=========================================")
            print("        MÓDULO DE DIAGNÓSTICO")
            print("=========================================")
            print("Módulo próximamente disponible.")

        # Inventario
        elif opcion == 5:

            print("\n=========================================")
            print("          MÓDULO DE INVENTARIO")
            print("=========================================")
            print("Módulo próximamente disponible.")

        # Facturación
        elif opcion == 6:

            print("\n=========================================")
            print("         MÓDULO DE FACTURACIÓN")
            print("=========================================")
            print("Módulo próximamente disponible.")

        # Reportes
        elif opcion == 7:

            print("\n=========================================")
            print("           MÓDULO DE REPORTES")
            print("=========================================")
            print("Módulo próximamente disponible.")

        # Salir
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
# EJECUTAR PROGRAMA
# ==========================================================

if __name__ == "__main__":

    main()