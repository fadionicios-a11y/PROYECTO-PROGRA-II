# ============================================================
# TALLER MECÁNICO MELGAR
# MÓDULO 4 - GESTIÓN DE VEHÍCULOS
# Lenguaje: Python
# ============================================================


# ============================================================
# LISTA PARA ALMACENAR LOS VEHÍCULOS
# ============================================================

vehiculos = []


# ============================================================
# FUNCIÓN PARA VERIFICAR SI UNA PLACA YA EXISTE
# ============================================================

def placa_existe(placa):

    for vehiculo in vehiculos:

        if vehiculo["placa"].lower() == placa.lower():
            return True

    return False


# ============================================================
# REGISTRAR VEHÍCULO
# ============================================================

def registrar_vehiculo():

    print("\n=========================================")
    print("        REGISTRO DE VEHÍCULO")
    print("=========================================")

    placa = input("Placa: ").strip()

    # Verificar que la placa no esté repetida
    if placa_existe(placa):

        print("\n❌ ERROR: Esta placa ya está registrada.")
        return

    marca = input("Marca: ").strip()

    modelo = input("Modelo: ").strip()

    # Validar año
    while True:

        try:

            anio = int(input("Año: "))

            if anio < 1900 or anio > 2026:

                print("❌ Introduzca un año válido.")

            else:

                break

        except ValueError:

            print("❌ Debe ingresar un número.")


    color = input("Color: ").strip()


    # Validar kilometraje
    while True:

        try:

            kilometraje = int(input("Kilometraje: "))

            if kilometraje < 0:

                print("❌ El kilometraje no puede ser negativo.")

            else:

                break

        except ValueError:

            print("❌ Debe ingresar un número.")


    combustible = input("Tipo de combustible: ").strip()

    numero_motor = input("Número de motor: ").strip()

    numero_chasis = input("Número de chasis: ").strip()


    # Código del cliente
    while True:

        try:

            codigo_cliente = int(
                input("Código del cliente propietario: ")
            )

            break

        except ValueError:

            print("❌ El código debe ser numérico.")


    # Crear el vehículo
    nuevo_vehiculo = {

        "placa": placa,
        "marca": marca,
        "modelo": modelo,
        "anio": anio,
        "color": color,
        "kilometraje": kilometraje,
        "combustible": combustible,
        "numero_motor": numero_motor,
        "numero_chasis": numero_chasis,
        "codigo_cliente": codigo_cliente
    }


    # Guardar vehículo
    vehiculos.append(nuevo_vehiculo)


    print("\n=========================================")
    print("   ✅ VEHÍCULO REGISTRADO CORRECTAMENTE")
    print("=========================================")


# ============================================================
# MOSTRAR TODOS LOS VEHÍCULOS
# ============================================================

def mostrar_vehiculos():

    if len(vehiculos) == 0:

        print("\n❌ No existen vehículos registrados.")
        return


    print("\n=========================================")
    print("          VEHÍCULOS REGISTRADOS")
    print("=========================================")


    for numero, vehiculo in enumerate(vehiculos, start=1):

        print(f"\nVehículo #{numero}")

        print("-----------------------------------------")

        print(f"Placa          : {vehiculo['placa']}")
        print(f"Marca          : {vehiculo['marca']}")
        print(f"Modelo         : {vehiculo['modelo']}")
        print(f"Año            : {vehiculo['anio']}")
        print(f"Color          : {vehiculo['color']}")
        print(f"Kilometraje    : {vehiculo['kilometraje']} km")
        print(f"Combustible    : {vehiculo['combustible']}")
        print(f"Motor          : {vehiculo['numero_motor']}")
        print(f"Chasis         : {vehiculo['numero_chasis']}")
        print(f"Código Cliente : {vehiculo['codigo_cliente']}")

        print("-----------------------------------------")


# ============================================================
# BUSCAR VEHÍCULO
# ============================================================

def buscar_vehiculo():

    placa = input("\nIngrese la placa del vehículo: ").strip()


    for vehiculo in vehiculos:

        if vehiculo["placa"].lower() == placa.lower():

            print("\n=========================================")
            print("          VEHÍCULO ENCONTRADO")
            print("=========================================")

            print(f"Placa          : {vehiculo['placa']}")
            print(f"Marca          : {vehiculo['marca']}")
            print(f"Modelo         : {vehiculo['modelo']}")
            print(f"Año            : {vehiculo['anio']}")
            print(f"Color          : {vehiculo['color']}")
            print(f"Kilometraje    : {vehiculo['kilometraje']} km")
            print(f"Combustible    : {vehiculo['combustible']}")
            print(f"Motor          : {vehiculo['numero_motor']}")
            print(f"Chasis         : {vehiculo['numero_chasis']}")
            print(f"Código Cliente : {vehiculo['codigo_cliente']}")

            return


    print("\n❌ Vehículo no encontrado.")


# ============================================================
# MENÚ DE VEHÍCULOS
# ============================================================

def menu_vehiculos():

    while True:

        print("\n=========================================")
        print("        GESTIÓN DE VEHÍCULOS")
        print("=========================================")

        print("1. Registrar vehículo")
        print("2. Mostrar vehículos")
        print("3. Buscar vehículo")
        print("4. Regresar")

        opcion = input("\nSeleccione una opción: ")


        if opcion == "1":

            registrar_vehiculo()


        elif opcion == "2":

            mostrar_vehiculos()


        elif opcion == "3":

            buscar_vehiculo()


        elif opcion == "4":

            print("\nRegresando al menú principal...")
            break


        else:

            print("\n❌ Opción incorrecta.")


# ============================================================
# EJECUTAR MÓDULO
# ============================================================

if __name__ == "__main__":

    menu_vehiculos()