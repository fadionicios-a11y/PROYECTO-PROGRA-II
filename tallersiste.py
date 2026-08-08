# =============================================
# TALLER el Inge
# Sistema Profesional de Gestión v1.0
# Módulo 1 ///////
# =============================================
include "clientes.py"
def login():
    usuario_correcto = "admin"
    password_correcta = "12345"

    for intento in range(1, 4):
        print(f"\nIntento {intento} de 3")

        usuario = input("USUARIO: ")
        password = input("CONTRASEÑA: ")

        if usuario == usuario_correcto and password == password_correcta:
            print("\nBienvenido al sistema.")
            return True
        else:
            print("\nUsuario o contraseña incorrectos.")

    return False


def menu_principal():
    while True:
        print("\n=========================================")
        print("          MENÚ PRINCIPAL")
        print("=========================================")
        print("1. Registrar Cliente")
        print("2. Registrar Vehículo")
        print("3. Servicios")
        print("4. Diagnóstico")
        print("5. Inventario")
        print("6. Facturación")
        print("7. Reportes")
        print("8. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("\nDebe ingresar un número.")
            continue

        if opcion == 1:
            print("\n[Módulo de Clientes próximamente]")

        elif opcion == 2:
            print("\n[Módulo de Vehículos próximamente]")

        elif opcion == 3:
            print("\n[Módulo de Servicios próximamente]")

        elif opcion == 4:
            print("\n[Módulo de Diagnóstico próximamente]")

        elif opcion == 5:
            print("\n[Módulo de Inventario próximamente]")

        elif opcion == 6:
            print("\n[Módulo de Facturación próximamente]")

        elif opcion == 7:
            print("\n[Módulo de Reportes próximamente]")

        elif opcion == 8:
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción inválida.")


def main():
    print("=============================================")
    print("      TALLER MECÁNICO el Inge")
    print(" Sistema Profesional de Gestión v1.0")
    print("=============================================")

    if login():
        menu_principal()
    else:
        print("\nAcceso denegado.")


if __name__ == "__main__":
    main()
