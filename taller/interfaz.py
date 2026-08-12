import tkinter as tk

ventana = tk.Tk()

ventana.title("Taller Mecánico Melgar")
ventana.geometry("900x600")

titulo = tk.Label(
    ventana,
    text="🚗 TALLER MECÁNICO MELGAR",
    font=("Arial", 24, "bold")
)

titulo.pack(pady=40)

subtitulo = tk.Label(
    ventana,
    text="Sistema Profesional de Gestión",
    font=("Arial", 14)
)

subtitulo.pack()

ventana.mainloop()