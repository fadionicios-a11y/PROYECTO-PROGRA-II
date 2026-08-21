import tkinter as tk
from tkinter import ttk, messagebox


# ==========================================================
# CONFIGURACIÓN PRINCIPAL
# ==========================================================

ventana = tk.Tk()

ventana.title("Taller Mecánico Melgar - Sistema de Gestión")
ventana.geometry("1150x720")
ventana.minsize(1000, 650)


# ==========================================================
# COLORES
# ==========================================================

COLOR_FONDO = "#F4F6F8"
COLOR_MENU = "#1F2937"
COLOR_MENU_HOVER = "#374151"
COLOR_PRINCIPAL = "#2563EB"
COLOR_TEXTO = "#111827"
COLOR_BLANCO = "#FFFFFF"
COLOR_VERDE = "#16A34A"
COLOR_ROJO = "#DC2626"
COLOR_GRIS = "#6B7280"
COLOR_NARANJA = "#EA580C"


# ==========================================================
# DATOS DEL SISTEMA
# ==========================================================

clientes = []
vehiculos = []
diagnosticos = []
facturas = []


# ==========================================================
# SERVICIOS DEL TALLER
# ==========================================================

servicios = [

    ("Cambio de aceite",
     "Cambio de aceite y revisión básica",
     350.00),

    ("Alineación",
     "Alineación de dirección",
     250.00),

    ("Balanceo",
     "Balanceo de ruedas",
     200.00),

    ("Diagnóstico computarizado",
     "Escaneo electrónico del vehículo",
     300.00),

    ("Cambio de pastillas de freno",
     "Cambio de pastillas",
     450.00),

    ("Servicio de frenos",
     "Revisión del sistema de frenos",
     600.00),

    ("Afinación del motor",
     "Servicio general de afinación",
     500.00),

    ("Cambio de filtro de aire",
     "Reemplazo del filtro",
     100.00),

    ("Cambio de filtro de combustible",
     "Reemplazo del filtro",
     175.00),

    ("Cambio de batería",
     "Instalación de batería",
     150.00),

    ("Cambio de bujías",
     "Reemplazo de bujías",
     300.00),

    ("Revisión general",
     "Inspección general del vehículo",
     200.00)
]


# ==========================================================
# INVENTARIO
# ==========================================================

inventario = [

    ("Aceite 5W-30", "Aceites", 20, 85.00),
    ("Aceite 10W-40", "Aceites", 20, 75.00),
    ("Aceite 20W-50", "Aceites", 15, 65.00),

    ("Filtro de aceite", "Filtros", 25, 45.00),
    ("Filtro de aire", "Filtros", 20, 80.00),
    ("Filtro de combustible", "Filtros", 15, 95.00),
    ("Filtro de cabina", "Filtros", 15, 70.00),

    ("Pastillas de freno delanteras", "Frenos", 10, 350.00),
    ("Pastillas de freno traseras", "Frenos", 10, 300.00),
    ("Líquido de frenos", "Frenos", 15, 55.00),

    ("Bujías", "Motor", 40, 45.00),
    ("Correa de distribución", "Motor", 8, 450.00),
    ("Correa auxiliar", "Motor", 10, 250.00),

    ("Refrigerante", "Refrigeración", 20, 60.00),
    ("Agua destilada", "Refrigeración", 20, 20.00),

    ("Batería 12V", "Eléctrico", 8, 850.00),
    ("Bombilla H4", "Eléctrico", 20, 45.00),

    ("Limpiador de frenos", "Limpieza", 15, 45.00),
    ("Desengrasante", "Limpieza", 15, 40.00)
]


# ==========================================================
# FUNCIONES GENERALES
# ==========================================================

def limpiar_contenido():

    for widget in contenido.winfo_children():
        widget.destroy()


def crear_titulo(texto, subtitulo=""):

    titulo = tk.Label(
        contenido,
        text=texto,
        font=("Arial", 24, "bold"),
        bg=COLOR_FONDO,
        fg=COLOR_TEXTO
    )

    titulo.pack(
        anchor="w",
        padx=35,
        pady=(30, 5)
    )

    if subtitulo:

        texto_subtitulo = tk.Label(
            contenido,
            text=subtitulo,
            font=("Arial", 11),
            bg=COLOR_FONDO,
            fg=COLOR_GRIS
        )

        texto_subtitulo.pack(
            anchor="w",
            padx=35,
            pady=(0, 20)
        )


# ==========================================================
# INICIO
# ==========================================================

def mostrar_inicio():

    limpiar_contenido()

    crear_titulo(
        "Panel Principal",
        "Bienvenido al Sistema Profesional de Gestión"
    )

    tarjetas = tk.Frame(
        contenido,
        bg=COLOR_FONDO
    )

    tarjetas.pack(
        fill="x",
        padx=30
    )

    crear_tarjeta(
        tarjetas,
        "👤",
        "CLIENTES",
        len(clientes),
        0
    )

    crear_tarjeta(
        tarjetas,
        "🚗",
        "VEHÍCULOS",
        len(vehiculos),
        1
    )

    crear_tarjeta(
        tarjetas,
        "🔧",
        "SERVICIOS",
        len(servicios),
        2
    )

    crear_tarjeta(
        tarjetas,
        "🧾",
        "FACTURAS",
        len(facturas),
        3
    )

    crear_tarjeta(
        tarjetas,
        "📦",
        "PRODUCTOS",
        len(inventario),
        4
    )

    crear_tarjeta(
        tarjetas,
        "🔍",
        "DIAGNÓSTICOS",
        len(diagnosticos),
        5
    )


def crear_tarjeta(
    padre,
    icono,
    titulo,
    valor,
    columna
):

    tarjeta = tk.Frame(
        padre,
        bg=COLOR_BLANCO,
        bd=1,
        relief="solid",
        width=170,
        height=130
    )

    tarjeta.grid(
        row=0,
        column=columna,
        padx=5,
        pady=10,
        sticky="nsew"
    )

    padre.grid_columnconfigure(
        columna,
        weight=1
    )

    tk.Label(
        tarjeta,
        text=icono,
        font=("Arial", 22),
        bg=COLOR_BLANCO
    ).pack(
        pady=(15, 0)
    )

    tk.Label(
        tarjeta,
        text=titulo,
        font=("Arial", 9, "bold"),
        bg=COLOR_BLANCO,
        fg=COLOR_GRIS
    ).pack()

    tk.Label(
        tarjeta,
        text=str(valor),
        font=("Arial", 21, "bold"),
        bg=COLOR_BLANCO,
        fg=COLOR_PRINCIPAL
    ).pack(
        pady=(2, 10)
    )


# ==========================================================
# CLIENTES
# ==========================================================

def mostrar_clientes():

    limpiar_contenido()

    crear_titulo(
        "Gestión de Clientes",
        "Registrar y consultar clientes del taller"
    )

    formulario = tk.Frame(
        contenido,
        bg=COLOR_BLANCO,
        bd=1,
        relief="solid"
    )

    formulario.pack(
        fill="x",
        padx=35,
        pady=10
    )

    tk.Label(
        formulario,
        text="Código",
        bg=COLOR_BLANCO
    ).grid(
        row=0,
        column=0,
        padx=15,
        pady=15
    )

    entrada_codigo = tk.Entry(
        formulario,
        width=20
    )

    entrada_codigo.grid(
        row=0,
        column=1,
        padx=15
    )

    tk.Label(
        formulario,
        text="Nombre",
        bg=COLOR_BLANCO
    ).grid(
        row=0,
        column=2
    )

    entrada_nombre = tk.Entry(
        formulario,
        width=25
    )

    entrada_nombre.grid(
        row=0,
        column=3,
        padx=15
    )

    tk.Label(
        formulario,
        text="DPI",
        bg=COLOR_BLANCO
    ).grid(
        row=1,
        column=0
    )

    entrada_dpi = tk.Entry(
        formulario,
        width=20
    )

    entrada_dpi.grid(
        row=1,
        column=1,
        padx=15,
        pady=10
    )

    tk.Label(
        formulario,
        text="Teléfono",
        bg=COLOR_BLANCO
    ).grid(
        row=1,
        column=2
    )

    entrada_telefono = tk.Entry(
        formulario,
        width=25
    )

    entrada_telefono.grid(
        row=1,
        column=3,
        padx=15
    )

    tk.Label(
        formulario,
        text="Dirección",
        bg=COLOR_BLANCO
    ).grid(
        row=2,
        column=0
    )

    entrada_direccion = tk.Entry(
        formulario,
        width=20
    )

    entrada_direccion.grid(
        row=2,
        column=1,
        padx=15,
        pady=10
    )

    def registrar():

        if (
            entrada_codigo.get() == ""
            or entrada_nombre.get() == ""
        ):

            messagebox.showwarning(
                "Datos incompletos",
                "Debe ingresar como mínimo código y nombre."
            )

            return

        cliente = {
            "codigo": entrada_codigo.get(),
            "nombre": entrada_nombre.get(),
            "dpi": entrada_dpi.get(),
            "telefono": entrada_telefono.get(),
            "direccion": entrada_direccion.get()
        }

        clientes.append(cliente)

        messagebox.showinfo(
            "Cliente registrado",
            "El cliente fue registrado correctamente."
        )

        mostrar_clientes()

    tk.Button(
        formulario,
        text="Registrar Cliente",
        command=registrar,
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BLANCO,
        font=("Arial", 10, "bold"),
        padx=15,
        pady=7
    ).grid(
        row=2,
        column=3,
        padx=15
    )

    tabla_frame = tk.Frame(
        contenido,
        bg=COLOR_FONDO
    )

    tabla_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=20
    )

    columnas = (
        "codigo",
        "nombre",
        "dpi",
        "telefono",
        "direccion"
    )

    tabla = ttk.Treeview(
        tabla_frame,
        columns=columnas,
        show="headings"
    )

    tabla.heading(
        "codigo",
        text="Código"
    )

    tabla.heading(
        "nombre",
        text="Nombre"
    )

    tabla.heading(
        "dpi",
        text="DPI"
    )

    tabla.heading(
        "telefono",
        text="Teléfono"
    )

    tabla.heading(
        "direccion",
        text="Dirección"
    )

    tabla.column(
        "codigo",
        width=80
    )

    tabla.column(
        "nombre",
        width=180
    )

    tabla.column(
        "dpi",
        width=150
    )

    tabla.column(
        "telefono",
        width=130
    )

    tabla.column(
        "direccion",
        width=220
    )

    tabla.pack(
        fill="both",
        expand=True
    )

    for cliente in clientes:

        tabla.insert(
            "",
            "end",
            values=(
                cliente["codigo"],
                cliente["nombre"],
                cliente["dpi"],
                cliente["telefono"],
                cliente["direccion"]
            )
        )


# ==========================================================
# VEHÍCULOS
# ==========================================================

def mostrar_vehiculos():

    limpiar_contenido()

    crear_titulo(
        "Gestión de Vehículos",
        "Registro de vehículos de los clientes"
    )

    formulario = tk.Frame(
        contenido,
        bg=COLOR_BLANCO,
        bd=1,
        relief="solid"
    )

    formulario.pack(
        fill="x",
        padx=35,
        pady=10
    )

    etiquetas = [
        "Código cliente",
        "Placa",
        "Marca",
        "Modelo",
        "Año",
        "Color"
    ]

    entradas = []

    for i, etiqueta in enumerate(etiquetas):

        tk.Label(
            formulario,
            text=etiqueta,
            bg=COLOR_BLANCO
        ).grid(
            row=0,
            column=i,
            padx=8,
            pady=15
        )

        entrada = tk.Entry(
            formulario,
            width=14
        )

        entrada.grid(
            row=1,
            column=i,
            padx=8,
            pady=5
        )

        entradas.append(entrada)

    def registrar():

        if (
            entradas[0].get() == ""
            or entradas[1].get() == ""
        ):

            messagebox.showwarning(
                "Datos incompletos",
                "Debe ingresar código de cliente y placa."
            )

            return

        vehiculo = {
            "cliente": entradas[0].get(),
            "placa": entradas[1].get(),
            "marca": entradas[2].get(),
            "modelo": entradas[3].get(),
            "anio": entradas[4].get(),
            "color": entradas[5].get()
        }

        vehiculos.append(vehiculo)

        messagebox.showinfo(
            "Vehículo registrado",
            "El vehículo fue registrado correctamente."
        )

        mostrar_vehiculos()

    tk.Button(
        formulario,
        text="Registrar",
        command=registrar,
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BLANCO,
        font=("Arial", 10, "bold")
    ).grid(
        row=2,
        column=2,
        columnspan=2,
        pady=15
    )

    tabla_frame = tk.Frame(
        contenido,
        bg=COLOR_FONDO
    )

    tabla_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=20
    )

    columnas = (
        "cliente",
        "placa",
        "marca",
        "modelo",
        "anio",
        "color"
    )

    tabla = ttk.Treeview(
        tabla_frame,
        columns=columnas,
        show="headings"
    )

    for columna in columnas:

        tabla.heading(
            columna,
            text=columna.capitalize()
        )

    tabla.pack(
        fill="both",
        expand=True
    )

    for vehiculo in vehiculos:

        tabla.insert(
            "",
            "end",
            values=(
                vehiculo["cliente"],
                vehiculo["placa"],
                vehiculo["marca"],
                vehiculo["modelo"],
                vehiculo["anio"],
                vehiculo["color"]
            )
        )


# ==========================================================
# SERVICIOS
# ==========================================================

def mostrar_servicios():

    limpiar_contenido()

    crear_titulo(
        "Servicios",
        "Servicios disponibles y precios del Taller Mecánico Melgar"
    )

    tabla_frame = tk.Frame(
        contenido,
        bg=COLOR_FONDO
    )

    tabla_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=10
    )

    columnas = (
        "codigo",
        "servicio",
        "descripcion",
        "precio"
    )

    tabla = ttk.Treeview(
        tabla_frame,
        columns=columnas,
        show="headings"
    )

    tabla.heading(
        "codigo",
        text="Código"
    )

    tabla.heading(
        "servicio",
        text="Servicio"
    )

    tabla.heading(
        "descripcion",
        text="Descripción"
    )

    tabla.heading(
        "precio",
        text="Precio"
    )

    tabla.column(
        "codigo",
        width=70
    )

    tabla.column(
        "servicio",
        width=230
    )

    tabla.column(
        "descripcion",
        width=350
    )

    tabla.column(
        "precio",
        width=120
    )

    tabla.pack(
        fill="both",
        expand=True
    )

    for numero, servicio in enumerate(
        servicios,
        start=1
    ):

        tabla.insert(
            "",
            "end",
            values=(
                numero,
                servicio[0],
                servicio[1],
                f"Q{servicio[2]:,.2f}"
            )
        )


# ==========================================================
# DIAGNÓSTICO
# ==========================================================

def mostrar_diagnostico():

    limpiar_contenido()

    crear_titulo(
        "Diagnóstico",
        "Control y seguimiento de diagnósticos"
    )

    formulario = tk.Frame(
        contenido,
        bg=COLOR_BLANCO,
        bd=1,
        relief="solid"
    )

    formulario.pack(
        fill="x",
        padx=35,
        pady=10
    )

    tk.Label(
        formulario,
        text="Placa del vehículo",
        bg=COLOR_BLANCO
    ).grid(
        row=0,
        column=0,
        padx=15,
        pady=15
    )

    placa = tk.Entry(
        formulario,
        width=20
    )

    placa.grid(
        row=0,
        column=1
    )

    tk.Label(
        formulario,
        text="Problema",
        bg=COLOR_BLANCO
    ).grid(
        row=1,
        column=0,
        padx=15
    )

    problema = tk.Entry(
        formulario,
        width=50
    )

    problema.grid(
        row=1,
        column=1,
        pady=10
    )

    tk.Label(
        formulario,
        text="Estado",
        bg=COLOR_BLANCO
    ).grid(
        row=2,
        column=0
    )

    estado = ttk.Combobox(
        formulario,
        values=[
            "Pendiente",
            "En reparación",
            "Reparado",
            "Entregado"
        ],
        state="readonly"
    )

    estado.grid(
        row=2,
        column=1,
        pady=10
    )

    estado.current(0)

    def registrar():

        if (
            placa.get() == ""
            or problema.get() == ""
        ):

            messagebox.showwarning(
                "Datos incompletos",
                "Complete los datos del diagnóstico."
            )

            return

        diagnosticos.append({
            "placa": placa.get(),
            "problema": problema.get(),
            "estado": estado.get()
        })

        messagebox.showinfo(
            "Diagnóstico",
            "Diagnóstico registrado correctamente."
        )

        mostrar_diagnostico()

    tk.Button(
        formulario,
        text="Registrar Diagnóstico",
        command=registrar,
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BLANCO,
        font=("Arial", 10, "bold")
    ).grid(
        row=3,
        column=1,
        pady=15
    )

    tabla_frame = tk.Frame(
        contenido,
        bg=COLOR_FONDO
    )

    tabla_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=20
    )

    columnas = (
        "placa",
        "problema",
        "estado"
    )

    tabla = ttk.Treeview(
        tabla_frame,
        columns=columnas,
        show="headings"
    )

    tabla.heading(
        "placa",
        text="Placa"
    )

    tabla.heading(
        "problema",
        text="Problema"
    )

    tabla.heading(
        "estado",
        text="Estado"
    )

    tabla.pack(
        fill="both",
        expand=True
    )

    for diagnostico in diagnosticos:

        tabla.insert(
            "",
            "end",
            values=(
                diagnostico["placa"],
                diagnostico["problema"],
                diagnostico["estado"]
            )
        )


# ==========================================================
# INVENTARIO
# ==========================================================

def mostrar_inventario():

    limpiar_contenido()

    crear_titulo(
        "Inventario",
        "Repuestos, productos, existencias y precios"
    )

    tabla_frame = tk.Frame(
        contenido,
        bg=COLOR_FONDO
    )

    tabla_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=10
    )

    columnas = (
        "codigo",
        "producto",
        "categoria",
        "cantidad",
        "precio"
    )

    tabla = ttk.Treeview(
        tabla_frame,
        columns=columnas,
        show="headings"
    )

    tabla.heading(
        "codigo",
        text="Código"
    )

    tabla.heading(
        "producto",
        text="Producto"
    )

    tabla.heading(
        "categoria",
        text="Categoría"
    )

    tabla.heading(
        "cantidad",
        text="Stock"
    )

    tabla.heading(
        "precio",
        text="Precio"
    )

    tabla.column(
        "codigo",
        width=70
    )

    tabla.column(
        "producto",
        width=250
    )

    tabla.column(
        "categoria",
        width=150
    )

    tabla.column(
        "cantidad",
        width=100
    )

    tabla.column(
        "precio",
        width=120
    )

    tabla.pack(
        fill="both",
        expand=True
    )

    for numero, producto in enumerate(
        inventario,
        start=1
    ):

        tabla.insert(
            "",
            "end",
            values=(
                numero,
                producto[0],
                producto[1],
                producto[2],
                f"Q{producto[3]:,.2f}"
            )
        )


# ==========================================================
# FACTURACIÓN MÚLTIPLE
# ==========================================================

def mostrar_facturacion():

    limpiar_contenido()

    crear_titulo(
        "Facturación",
        "Agregue varios servicios y repuestos a una misma factura"
    )

    # ------------------------------------------------------
    # DATOS DEL CLIENTE
    # ------------------------------------------------------

    datos_frame = tk.Frame(
        contenido,
        bg=COLOR_BLANCO,
        bd=1,
        relief="solid"
    )

    datos_frame.pack(
        fill="x",
        padx=35,
        pady=5
    )

    tk.Label(
        datos_frame,
        text="Cliente:",
        font=("Arial", 10, "bold"),
        bg=COLOR_BLANCO
    ).grid(
        row=0,
        column=0,
        padx=15,
        pady=12
    )

    entrada_cliente = tk.Entry(
        datos_frame,
        width=30
    )

    entrada_cliente.grid(
        row=0,
        column=1,
        padx=10
    )

    tk.Label(
        datos_frame,
        text="Placa:",
        font=("Arial", 10, "bold"),
        bg=COLOR_BLANCO
    ).grid(
        row=0,
        column=2,
        padx=15
    )

    entrada_placa = tk.Entry(
        datos_frame,
        width=20
    )

    entrada_placa.grid(
        row=0,
        column=3,
        padx=10
    )

    # ------------------------------------------------------
    # FRAME PARA AGREGAR SERVICIOS
    # ------------------------------------------------------

    agregar_frame = tk.Frame(
        contenido,
        bg=COLOR_FONDO
    )

    agregar_frame.pack(
        fill="x",
        padx=35,
        pady=15
    )

    # ------------------------------------------------------
    # SERVICIOS
    # ------------------------------------------------------

    servicio_frame = tk.LabelFrame(
        agregar_frame,
        text=" Agregar Servicio ",
        font=("Arial", 10, "bold"),
        bg=COLOR_BLANCO,
        padx=15,
        pady=10
    )

    servicio_frame.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(0, 8)
    )

    nombres_servicios = [
        servicio[0]
        for servicio in servicios
    ]

    servicio_combo = ttk.Combobox(
        servicio_frame,
        values=nombres_servicios,
        width=35,
        state="readonly"
    )

    servicio_combo.pack(
        side="left",
        padx=10
    )

    servicio_combo.current(0)

    def agregar_servicio():

        indice = servicio_combo.current()

        if indice < 0:
            return

        nombre = servicios[indice][0]
        precio = servicios[indice][2]

        tabla_detalle.insert(
            "",
            "end",
            values=(
                "Servicio",
                nombre,
                "1",
                f"Q{precio:,.2f}"
            )
        )

        calcular_total()

    tk.Button(
        servicio_frame,
        text="+ Agregar",
        command=agregar_servicio,
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BLANCO,
        font=("Arial", 10, "bold"),
        padx=10
    ).pack(
        side="left"
    )

    # ------------------------------------------------------
    # REPUESTOS
    # ------------------------------------------------------

    repuesto_frame = tk.LabelFrame(
        agregar_frame,
        text=" Agregar Repuesto ",
        font=("Arial", 10, "bold"),
        bg=COLOR_BLANCO,
        padx=15,
        pady=10
    )

    repuesto_frame.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(8, 0)
    )

    nombres_repuestos = [
        producto[0]
        for producto in inventario
    ]

    repuesto_combo = ttk.Combobox(
        repuesto_frame,
        values=nombres_repuestos,
        width=30,
        state="readonly"
    )

    repuesto_combo.pack(
        side="left",
        padx=10
    )

    repuesto_combo.current(0)

    def agregar_repuesto():

        indice = repuesto_combo.current()

        if indice < 0:
            return

        producto = inventario[indice]

        nombre = producto[0]
        cantidad = producto[2]
        precio = producto[3]

        if cantidad <= 0:

            messagebox.showwarning(
                "Sin existencias",
                f"No hay existencias de:\n{nombre}"
            )

            return

        tabla_detalle.insert(
            "",
            "end",
            values=(
                "Repuesto",
                nombre,
                "1",
                f"Q{precio:,.2f}"
            )
        )

        calcular_total()

    tk.Button(
        repuesto_frame,
        text="+ Agregar",
        command=agregar_repuesto,
        bg=COLOR_NARANJA,
        fg=COLOR_BLANCO,
        font=("Arial", 10, "bold"),
        padx=10
    ).pack(
        side="left"
    )

    # ------------------------------------------------------
    # DETALLE DE FACTURA
    # ------------------------------------------------------

    detalle_frame = tk.LabelFrame(
        contenido,
        text=" Detalle de la Factura ",
        font=("Arial", 11, "bold"),
        bg=COLOR_FONDO,
        padx=10,
        pady=10
    )

    detalle_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=5
    )

    columnas = (
        "tipo",
        "descripcion",
        "cantidad",
        "precio"
    )

    tabla_detalle = ttk.Treeview(
        detalle_frame,
        columns=columnas,
        show="headings",
        height=8
    )

    tabla_detalle.heading(
        "tipo",
        text="Tipo"
    )

    tabla_detalle.heading(
        "descripcion",
        text="Descripción"
    )

    tabla_detalle.heading(
        "cantidad",
        text="Cantidad"
    )

    tabla_detalle.heading(
        "precio",
        text="Precio"
    )

    tabla_detalle.column(
        "tipo",
        width=100
    )

    tabla_detalle.column(
        "descripcion",
        width=400
    )

    tabla_detalle.column(
        "cantidad",
        width=100
    )

    tabla_detalle.column(
        "precio",
        width=150
    )

    tabla_detalle.pack(
        fill="both",
        expand=True
    )

    # ------------------------------------------------------
    # QUITAR ELEMENTO
    # ------------------------------------------------------

    botones_detalle = tk.Frame(
        detalle_frame,
        bg=COLOR_FONDO
    )

    botones_detalle.pack(
        fill="x",
        pady=8
    )

    def quitar_elemento():

        seleccion = tabla_detalle.selection()

        if not seleccion:

            messagebox.showwarning(
                "Seleccionar elemento",
                "Seleccione un elemento de la factura."
            )

            return

        for elemento in seleccion:

            tabla_detalle.delete(elemento)

        calcular_total()

    tk.Button(
        botones_detalle,
        text="🗑 Quitar seleccionado",
        command=quitar_elemento,
        bg=COLOR_ROJO,
        fg=COLOR_BLANCO,
        font=("Arial", 10, "bold")
    ).pack(
        side="left"
    )

    # ------------------------------------------------------
    # TOTAL
    # ------------------------------------------------------

    total_frame = tk.Frame(
        contenido,
        bg=COLOR_BLANCO,
        bd=1,
        relief="solid"
    )

    total_frame.pack(
        fill="x",
        padx=35,
        pady=10
    )

    total_label = tk.Label(
        total_frame,
        text="TOTAL: Q0.00",
        font=("Arial", 20, "bold"),
        bg=COLOR_BLANCO,
        fg=COLOR_VERDE
    )

    total_label.pack(
        side="right",
        padx=25,
        pady=15
    )

    def calcular_total():

        total = 0.0

        for elemento in tabla_detalle.get_children():

            datos = tabla_detalle.item(elemento)["values"]

            precio_texto = str(
                datos[3]
            ).replace(
                "Q",
                ""
            ).replace(
                ",",
                ""
            )

            try:

                precio = float(
                    precio_texto
                )

                total += precio

            except ValueError:

                pass

        total_label.config(
            text=f"TOTAL: Q{total:,.2f}"
        )

        return total

    # ------------------------------------------------------
    # GENERAR FACTURA
    # ------------------------------------------------------

    def generar_factura():

        cliente = entrada_cliente.get().strip()
        placa = entrada_placa.get().strip()

        if cliente == "" or placa == "":

            messagebox.showwarning(
                "Datos incompletos",
                "Ingrese el nombre del cliente y la placa."
            )

            return

        elementos = tabla_detalle.get_children()

        if len(elementos) == 0:

            messagebox.showwarning(
                "Factura vacía",
                "Debe agregar al menos un servicio o repuesto."
            )

            return

        total = calcular_total()

        detalles = []

        for elemento in elementos:

            datos = tabla_detalle.item(elemento)["values"]

            detalles.append({
                "tipo": datos[0],
                "descripcion": datos[1],
                "cantidad": datos[2],
                "precio": datos[3]
            })

        factura = {
            "numero": len(facturas) + 1,
            "cliente": cliente,
            "placa": placa,
            "detalles": detalles,
            "total": total
        }

        facturas.append(factura)

        # Descontar los repuestos utilizados
        for detalle in detalles:

            if detalle["tipo"] == "Repuesto":

                nombre_repuesto = detalle["descripcion"]

                for i, producto in enumerate(inventario):

                    if producto[0] == nombre_repuesto:

                        nueva_cantidad = producto[2] - 1

                        inventario[i] = (
                            producto[0],
                            producto[1],
                            nueva_cantidad,
                            producto[3]
                        )

                        break

        mostrar_factura_generada(
            factura
        )

    tk.Button(
        total_frame,
        text="GENERAR FACTURA",
        command=generar_factura,
        bg=COLOR_VERDE,
        fg=COLOR_BLANCO,
        font=("Arial", 11, "bold"),
        padx=25,
        pady=10
    ).pack(
        side="left",
        padx=25,
        pady=10
    )


# ==========================================================
# MOSTRAR FACTURA GENERADA
# ==========================================================

def mostrar_factura_generada(factura):

    ventana_factura = tk.Toplevel(
        ventana
    )

    ventana_factura.title(
        f"Factura #{factura['numero']}"
    )

    ventana_factura.geometry(
        "650x650"
    )

    ventana_factura.configure(
        bg=COLOR_BLANCO
    )

    # Encabezado

    tk.Label(
        ventana_factura,
        text="TALLER MECÁNICO MELGAR",
        font=("Arial", 22, "bold"),
        bg=COLOR_BLANCO,
        fg=COLOR_TEXTO
    ).pack(
        pady=(25, 5)
    )

    tk.Label(
        ventana_factura,
        text="FACTURA",
        font=("Arial", 14, "bold"),
        bg=COLOR_BLANCO,
        fg=COLOR_PRINCIPAL
    ).pack()

    tk.Label(
        ventana_factura,
        text=f"Factura No. {factura['numero']}",
        font=("Arial", 10),
        bg=COLOR_BLANCO,
        fg=COLOR_GRIS
    ).pack(
        pady=(5, 20)
    )

    # Cliente

    datos = tk.Frame(
        ventana_factura,
        bg=COLOR_BLANCO
    )

    datos.pack(
        fill="x",
        padx=40
    )

    tk.Label(
        datos,
        text=f"Cliente: {factura['cliente']}",
        font=("Arial", 11, "bold"),
        bg=COLOR_BLANCO
    ).pack(
        anchor="w"
    )

    tk.Label(
        datos,
        text=f"Placa: {factura['placa']}",
        font=("Arial", 11),
        bg=COLOR_BLANCO
    ).pack(
        anchor="w",
        pady=(3, 15)
    )

    # Tabla

    columnas = (
        "tipo",
        "descripcion",
        "cantidad",
        "precio"
    )

    tabla = ttk.Treeview(
        ventana_factura,
        columns=columnas,
        show="headings",
        height=12
    )

    tabla.heading(
        "tipo",
        text="Tipo"
    )

    tabla.heading(
        "descripcion",
        text="Descripción"
    )

    tabla.heading(
        "cantidad",
        text="Cant."
    )

    tabla.heading(
        "precio",
        text="Precio"
    )

    tabla.column(
        "tipo",
        width=90
    )

    tabla.column(
        "descripcion",
        width=280
    )

    tabla.column(
        "cantidad",
        width=70
    )

    tabla.column(
        "precio",
        width=120
    )

    tabla.pack(
        fill="both",
        expand=True,
        padx=40
    )

    for detalle in factura["detalles"]:

        tabla.insert(
            "",
            "end",
            values=(
                detalle["tipo"],
                detalle["descripcion"],
                detalle["cantidad"],
                detalle["precio"]
            )
        )

    # Total

    tk.Label(
        ventana_factura,
        text=f"TOTAL: Q{factura['total']:,.2f}",
        font=("Arial", 20, "bold"),
        bg=COLOR_BLANCO,
        fg=COLOR_VERDE
    ).pack(
        anchor="e",
        padx=40,
        pady=20
    )

    tk.Label(
        ventana_factura,
        text="Gracias por confiar en Taller Mecánico Melgar",
        font=("Arial", 10),
        bg=COLOR_BLANCO,
        fg=COLOR_GRIS
    ).pack(
        pady=(0, 20)
    )

    tk.Button(
        ventana_factura,
        text="Cerrar",
        command=ventana_factura.destroy,
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BLANCO,
        font=("Arial", 10, "bold"),
        padx=25,
        pady=7
    ).pack(
        pady=(0, 20)
    )


# ==========================================================
# MOSTRAR FACTURAS
# ==========================================================

def mostrar_facturas():

    limpiar_contenido()

    crear_titulo(
        "Facturas",
        "Historial de facturas generadas"
    )

    if len(facturas) == 0:

        tk.Label(
            contenido,
            text="No existen facturas registradas.",
            font=("Arial", 14),
            bg=COLOR_FONDO,
            fg=COLOR_GRIS
        ).pack(
            pady=50
        )

        return

    tabla_frame = tk.Frame(
        contenido,
        bg=COLOR_FONDO
    )

    tabla_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=10
    )

    columnas = (
        "numero",
        "cliente",
        "placa",
        "elementos",
        "total"
    )

    tabla = ttk.Treeview(
        tabla_frame,
        columns=columnas,
        show="headings"
    )

    tabla.heading(
        "numero",
        text="Factura"
    )

    tabla.heading(
        "cliente",
        text="Cliente"
    )

    tabla.heading(
        "placa",
        text="Placa"
    )

    tabla.heading(
        "elementos",
        text="Elementos"
    )

    tabla.heading(
        "total",
        text="Total"
    )

    tabla.column(
        "numero",
        width=90
    )

    tabla.column(
        "cliente",
        width=220
    )

    tabla.column(
        "placa",
        width=120
    )

    tabla.column(
        "elementos",
        width=100
    )

    tabla.column(
        "total",
        width=140
    )

    tabla.pack(
        fill="both",
        expand=True
    )

    for factura in facturas:

        tabla.insert(
            "",
            "end",
            values=(
                factura["numero"],
                factura["cliente"],
                factura["placa"],
                len(factura["detalles"]),
                f"Q{factura['total']:,.2f}"
            )
        )


# ==========================================================
# MENÚ FACTURACIÓN
# ==========================================================

def menu_facturacion():

    limpiar_contenido()

    crear_titulo(
        "Facturación",
        "Generar y consultar facturas"
    )

    botones = tk.Frame(
        contenido,
        bg=COLOR_FONDO
    )

    botones.pack(
        pady=20
    )

    tk.Button(
        botones,
        text="🧾 Nueva Factura",
        command=mostrar_facturacion,
        bg=COLOR_VERDE,
        fg=COLOR_BLANCO,
        font=("Arial", 12, "bold"),
        padx=30,
        pady=15
    ).grid(
        row=0,
        column=0,
        padx=15
    )

    tk.Button(
        botones,
        text="📋 Ver Facturas",
        command=mostrar_facturas,
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BLANCO,
        font=("Arial", 12, "bold"),
        padx=30,
        pady=15
    ).grid(
        row=0,
        column=1,
        padx=15
    )


# ==========================================================
# REPORTES
# ==========================================================

def mostrar_reportes():

    limpiar_contenido()

    crear_titulo(
        "Reportes",
        "Resumen general del Taller Mecánico Melgar"
    )

    total_facturado = sum(
        factura["total"]
        for factura in facturas
    )

    datos = [

        (
            "👤",
            "Clientes registrados",
            len(clientes)
        ),

        (
            "🚗",
            "Vehículos registrados",
            len(vehiculos)
        ),

        (
            "🔧",
            "Servicios disponibles",
            len(servicios)
        ),

        (
            "🔍",
            "Diagnósticos",
            len(diagnosticos)
        ),

        (
            "📦",
            "Productos en inventario",
            len(inventario)
        ),

        (
            "🧾",
            "Facturas generadas",
            len(facturas)
        ),

        (
            "💰",
            "Total facturado",
            f"Q{total_facturado:,.2f}"
        )
    ]

    for i, dato in enumerate(datos):

        fila = i // 2
        columna = i % 2

        tarjeta = tk.Frame(
            contenido,
            bg=COLOR_BLANCO,
            bd=1,
            relief="solid"
        )

        tarjeta.grid(
            row=fila + 1,
            column=columna,
            padx=35,
            pady=10,
            sticky="nsew"
        )

        tk.Label(
            tarjeta,
            text=dato[0],
            font=("Arial", 24),
            bg=COLOR_BLANCO
        ).pack(
            side="left",
            padx=20,
            pady=15
        )

        info = tk.Frame(
            tarjeta,
            bg=COLOR_BLANCO
        )

        info.pack(
            side="left",
            pady=15
        )

        tk.Label(
            info,
            text=dato[1],
            font=("Arial", 10, "bold"),
            bg=COLOR_BLANCO,
            fg=COLOR_GRIS
        ).pack(
            anchor="w"
        )

        tk.Label(
            info,
            text=str(dato[2]),
            font=("Arial", 18, "bold"),
            bg=COLOR_BLANCO,
            fg=COLOR_PRINCIPAL
        ).pack(
            anchor="w"
        )

    contenido.grid_columnconfigure(
        0,
        weight=1
    )

    contenido.grid_columnconfigure(
        1,
        weight=1
    )


# ==========================================================
# SALIR
# ==========================================================

def salir():

    respuesta = messagebox.askyesno(
        "Salir",
        "¿Está seguro de que desea salir?"
    )

    if respuesta:

        ventana.destroy()


# ==========================================================
# MENÚ LATERAL
# ==========================================================

menu = tk.Frame(
    ventana,
    bg=COLOR_MENU,
    width=240
)

menu.pack(
    side="left",
    fill="y"
)

menu.pack_propagate(False)


# ==========================================================
# LOGO
# ==========================================================

logo = tk.Frame(
    menu,
    bg=COLOR_MENU
)

logo.pack(
    fill="x",
    pady=25
)

tk.Label(
    logo,
    text="🚗",
    font=("Arial", 35),
    bg=COLOR_MENU,
    fg=COLOR_BLANCO
).pack()

tk.Label(
    logo,
    text="TALLER MECÁNICO",
    font=("Arial", 13, "bold"),
    bg=COLOR_MENU,
    fg=COLOR_BLANCO
).pack()

tk.Label(
    logo,
    text="MELGAR",
    font=("Arial", 17, "bold"),
    bg=COLOR_MENU,
    fg="#60A5FA"
).pack()

tk.Label(
    logo,
    text="Sistema de Gestión",
    font=("Arial", 9),
    bg=COLOR_MENU,
    fg="#D1D5DB"
).pack(
    pady=(3, 0)
)


# ==========================================================
# BOTONES DEL MENÚ
# ==========================================================

def crear_boton_menu(
    texto,
    comando
):

    boton = tk.Button(
        menu,
        text=texto,
        command=comando,
        bg=COLOR_MENU,
        fg=COLOR_BLANCO,
        activebackground=COLOR_MENU_HOVER,
        activeforeground=COLOR_BLANCO,
        font=("Arial", 11, "bold"),
        anchor="w",
        relief="flat",
        bd=0,
        padx=25,
        pady=12,
        cursor="hand2"
    )

    boton.pack(
        fill="x",
        pady=1
    )

    return boton


crear_boton_menu(
    "🏠   Inicio",
    mostrar_inicio
)

crear_boton_menu(
    "👤   Clientes",
    mostrar_clientes
)

crear_boton_menu(
    "🚗   Vehículos",
    mostrar_vehiculos
)

crear_boton_menu(
    "🔧   Servicios",
    mostrar_servicios
)

crear_boton_menu(
    "🔍   Diagnóstico",
    mostrar_diagnostico
)

crear_boton_menu(
    "📦   Inventario",
    mostrar_inventario
)

crear_boton_menu(
    "🧾   Facturación",
    menu_facturacion
)

crear_boton_menu(
    "📊   Reportes",
    mostrar_reportes
)


tk.Frame(
    menu,
    bg="#4B5563",
    height=1
).pack(
    fill="x",
    padx=20,
    pady=15
)


crear_boton_menu(
    "❌   Salir",
    salir
)


# ==========================================================
# CONTENIDO PRINCIPAL
# ==========================================================

contenido = tk.Frame(
    ventana,
    bg=COLOR_FONDO
)

contenido.pack(
    side="right",
    fill="both",
    expand=True
)


# ==========================================================
# ESTILO DE TABLAS
# ==========================================================

estilo = ttk.Style()

try:

    estilo.theme_use("clam")

except tk.TclError:

    pass


estilo.configure(
    "Treeview",
    rowheight=32,
    font=("Arial", 10)
)

estilo.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold")
)


# ==========================================================
# INICIAR APLICACIÓN
# ==========================================================

mostrar_inicio()

ventana.mainloop()