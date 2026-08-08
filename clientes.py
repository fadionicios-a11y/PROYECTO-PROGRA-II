import struct


class Client:
    """Estructura que almacena los datos de un cliente"""
    def __init__(self, codigo=0, nombre="", dpi="", telefono="", direccion=""):
        self.codigo = codigo
        self.nombre = nombre
        self.dpi = dpi
        self.telefono = telefono
        self.direccion = direccion


def registrarCliente():
    pass


def mostrarCliente():
    pass
