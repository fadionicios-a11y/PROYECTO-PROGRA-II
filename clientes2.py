class Cliente:
    def __init__(self):
        self.codigo = ""
        self.nombre = ""
        self.dpi = ""
        self.telefono = ""
        self.direccion = ""


cliente = Cliente()


def registrarCliente():
    print("\n========== REGISTRO DE CLIENTE ==========")

    cliente.codigo = input("Código: ")
    cliente.nombre = input("Nombre: ")
    cliente.dpi = input("DPI: ")
    cliente.telefono = input("Teléfono: ")
    cliente.direccion = input("Dirección: ")

    print("\nCliente registrado correctamente.\n")


def mostrarCliente():
    print("\n=========== DATOS DEL CLIENTE ===========\n")

    print(f"Código     : {cliente.codigo}")
    print(f"Nombre     : {cliente.nombre}")
    print(f"DPI         : {cliente.dpi}")
    print(f"Teléfono    : {cliente.telefono}")
    print(f"Dirección   : {cliente.direccion}")


if __name__ == "__main__":
    registrarCliente();
    mostrarCliente();
    beak;
