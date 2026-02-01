"""Módulo de ventas: datos y UI."""

from Conexion import cconexion
import mysql.connector


class Ventas:
    @staticmethod
    def mostrarVentas():
        """Obtiene lista de ventas."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return []
            cursor = cone.cursor()
            cursor.execute("SELECT * FROM ventas")
            datos = cursor.fetchall()
            cone.close()
            return datos
        except mysql.connector.Error as error:
            print("Error:", error)

    @staticmethod
    def ingresarVentas(id, nombre, precio, nro, fecha):
        """Inserta una venta en la base."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = """
            INSERT INTO ventas (id, nombre, precio, nro_ventas, fecha)
            VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (id, nombre, precio, nro, fecha))
            cone.commit()
            cone.close()
        except mysql.connector.Error as error:
            print("Error:", error)

    def modificarVentas(idVentas, nombresVentas, precioVentas, nroVentas, fechaVentas):
        """Actualiza una venta existente."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "UPDATE ventas set ventas.nombre =%s, ventas.precio =%s, ventas.nro_ventas =%s, ventas.fecha=%s Where ventas.id =%s;"
            valores = (nombresVentas, precioVentas, nroVentas, fechaVentas, idVentas)
            cursor.execute(sql, valores)
            cone.commit()
            print(cursor.rowcount, "Registro actualizado")
            cone.close()
        except mysql.connector.Error as error:
            print("Error de ingreso ingreso de datos{}".format(error))

    def eliminarVentas(idVentas):
        """Elimina una venta por ID."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "DELETE from ventas WHERE ventas.id=%s;"
            valores = (idVentas,)
            cursor.execute(sql, valores)
            cone.commit()
            print(cursor.rowcount, "Registro eliminado")
            cone.close()
        except mysql.connector.Error as error:
            print("Error de ingreso ingreso de datos{}".format(error))


import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from Theme import (
    BG_MAIN,
    BG_CARD,
    BG_INPUT,
    BG_BUTTON,
    BG_BUTTON_HOVER,
    ACCENT,
    ACCENT_HOVER,
    FG_TEXT,
    FG_MUTED,
    BORDER,
    FONT_LABEL,
    FONT_INPUT,
    FONT_BUTTON,
    apply_chrome,
    apply_ttk_style,
)
from Dialogs import dialog_info, dialog_error


class FormularioVentas:
    global texboxIdventas
    texboxIdVentas = None

    global texboxNombreVentas
    texboxNombreVentas = None

    global texboxPrecioVentas
    texboxPrecioVentas = None

    global texboxNroVentas
    texboxNroVentas = None

    global texboxFechaVentas
    texboxFechaVentas = None

    global base
    base = None

    global tree
    tree = None


def dark_button(parent, text, command, primary=False):
    """Botón oscuro con hover."""
    bg = ACCENT if primary else BG_BUTTON
    hover = ACCENT_HOVER if primary else BG_BUTTON_HOVER

    btn = tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg=FG_TEXT,
        activebackground=hover,
        activeforeground=FG_TEXT,
        bd=0,
        font=FONT_BUTTON,
        cursor="hand2",
        relief="flat"
    )

    def on_enter(_):
        btn.configure(bg=hover)

    def on_leave(_):
        btn.configure(bg=bg)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn


def ventasFormulario():
    """Construye la ventana de ventas."""
    global texboxIdVentas
    global texboxNombreVentas
    global texboxPrecioVentas
    global texboxNroVentas
    global texboxFechaVentas
    global tree
    global base

    try:
        base = Toplevel()
        apply_chrome(base, "StockARG", 1400, 480)
        apply_ttk_style(base)

        content = tk.Frame(base, bg=BG_MAIN)
        content.pack(fill="both", expand=True)

        groupbox = LabelFrame(
            content,
            text="Datos de las Ventas",
            padx=12,
            pady=12,
            bg=BG_CARD,
            fg=FG_TEXT,
            font=FONT_LABEL,
            highlightbackground=BORDER,
            highlightthickness=1,
            bd=0
        )
        groupbox.grid(row=0, column=0, padx=16, pady=16, sticky="n")

        texboxIdVentas_label = Label(groupbox, text="Id Producto:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        texboxIdVentas_label.grid(row=0, column=0, sticky="w", pady=4)
        texboxIdVentas = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxIdVentas.grid(row=0, column=1, pady=4, ipadx=6, ipady=4)

        texboxNombreVentas_label = Label(groupbox, text="Nombre:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        texboxNombreVentas_label.grid(row=1, column=0, sticky="w", pady=4)
        texboxNombreVentas = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxNombreVentas.grid(row=1, column=1, pady=4, ipadx=6, ipady=4)

        texboxPrecioVentas_label = Label(groupbox, text="Precio:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        texboxPrecioVentas_label.grid(row=2, column=0, sticky="w", pady=4)
        texboxPrecioVentas = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxPrecioVentas.grid(row=2, column=1, pady=4, ipadx=6, ipady=4)

        texboxNroVentas_label = Label(groupbox, text="Nro de Ventas:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        texboxNroVentas_label.grid(row=3, column=0, sticky="w", pady=4)
        texboxNroVentas = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxNroVentas.grid(row=3, column=1, pady=4, ipadx=6, ipady=4)

        texboxFechaVentas_label = Label(groupbox, text="Fecha:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        texboxFechaVentas_label.grid(row=4, column=0, sticky="w", pady=4)
        texboxFechaVentas = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxFechaVentas.grid(row=4, column=1, pady=4, ipadx=6, ipady=4)

        btn_row = tk.Frame(groupbox, bg=BG_CARD)
        btn_row.grid(row=5, column=0, columnspan=2, pady=(10, 0))

        dark_button(btn_row, "Guardar", guardarRegistros, primary=True).grid(row=0, column=0, padx=6, ipady=4, ipadx=8)
        dark_button(btn_row, "Editar", modificarRegistros).grid(row=0, column=1, padx=6, ipady=4, ipadx=8)
        dark_button(btn_row, "Eliminar", eliminarRegistros).grid(row=0, column=2, padx=6, ipady=4, ipadx=8)

        groupbox = LabelFrame(
            content,
            text="Lista de Ventas",
            padx=12,
            pady=12,
            bg=BG_CARD,
            fg=FG_TEXT,
            font=FONT_LABEL,
            highlightbackground=BORDER,
            highlightthickness=1,
            bd=0
        )
        groupbox.grid(row=0, column=1, padx=16, pady=16, sticky="n")

        tree = ttk.Treeview(
            groupbox,
            columns=("Id Producto", "Nombre", "Precio", "Nro de Ventas", "Fecha"),
            show="headings",
            height=8,
            style="Dark.Treeview"
        )
        tree.column("# 1", anchor=CENTER)
        tree.heading("# 1", text="Id Producto")
        tree.column("# 2", anchor=CENTER)
        tree.heading("# 2", text="Nombre")
        tree.column("# 3", anchor=CENTER)
        tree.heading("# 3", text="Precio")
        tree.column("# 4", anchor=CENTER)
        tree.heading("# 4", text="Nro de Ventas")
        tree.column("# 5", anchor=CENTER)
        tree.heading("# 5", text="Fecha")

        for row in Ventas.mostrarVentas():
            tree.insert("", "end", values=row)

        tree.bind("<<TreeviewSelect>>", seleccionarRegistro)
        tree.pack(fill="both", expand=True)
        return
    except ValueError as error:
        print("Error al mostrar la interfaz, error: {}".format(error))


def guardarRegistros():
    """Guarda una venta nueva."""
    global texboxIdVentas, texboxNombreVentas, texboxPrecioVentas, texboxNroVentas, texboxFechaVentas
    try:
        if texboxIdVentas is None or texboxNombreVentas is None or texboxPrecioVentas is None or texboxNroVentas is None or texboxFechaVentas is None:
            print("Los widgets no estan inicializados")
            return
        idVentas = texboxIdVentas.get().strip()
        nombreVentas = texboxNombreVentas.get().strip()
        precioVentas = texboxPrecioVentas.get().strip()
        nroVentas = texboxNroVentas.get().strip()
        FechaVentas = texboxFechaVentas.get().strip()
        if not all([idVentas, nombreVentas, precioVentas, nroVentas, FechaVentas]):
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return

        Ventas.ingresarVentas(idVentas, nombreVentas, precioVentas, nroVentas, FechaVentas)
        dialog_info(base, "Informacion", "Los datos fueron guardados")

        actualizarTreeView()

        texboxNombreVentas.delete(0, END)
        texboxPrecioVentas.delete(0, END)
        texboxNroVentas.delete(0, END)
        texboxFechaVentas.delete(0, END)
    except ValueError as error:
        print("Error al ingresar los datos {}".format(error))


def actualizarTreeView():
    """Refresca el listado de ventas."""
    global tree
    try:
        tree.delete(*tree.get_children())
        for row in Ventas.mostrarVentas():
            tree.insert("", "end", values=row)
    except ValueError as error:
        print("Error al acutalizar la tabla{}".format(error))


def seleccionarRegistro(event):
    """Carga la fila seleccionada en el formulario."""
    try:
        itemSeleccionado = tree.focus()
        if itemSeleccionado:
            values = tree.item(itemSeleccionado)['values']

            texboxIdVentas.delete(0, END)
            texboxIdVentas.insert(0, values[0])
            texboxNombreVentas.delete(0, END)
            texboxNombreVentas.insert(0, values[1])
            texboxPrecioVentas.delete(0, END)
            texboxPrecioVentas.insert(0, values[2])
            texboxNroVentas.delete(0, END)
            texboxNroVentas.insert(0, values[3])
            texboxFechaVentas.delete(0, END)
            texboxFechaVentas.insert(0, values[4])
    except ValueError as error:
        print("Error al seleccionar registro{}".format(error))


def modificarRegistros():
    """Edita una venta existente."""
    global texboxIdVentas, texboxNombreVentas, texboxPrecioVentas, texboxNroVentas, texboxFechaVentas
    try:
        if texboxIdVentas is None or texboxNombreVentas is None or texboxPrecioVentas is None or texboxNroVentas is None or texboxFechaVentas is None:
            print("Los widgets no estan inicializados")
            return
        idVentas = texboxIdVentas.get().strip()
        nombreVentas = texboxNombreVentas.get().strip()
        precioVentas = texboxPrecioVentas.get().strip()
        nroVentas = texboxNroVentas.get().strip()
        fechaVentas = texboxFechaVentas.get().strip()
        if not all([idVentas, nombreVentas, precioVentas, nroVentas, fechaVentas]):
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return
        Ventas.modificarVentas(idVentas, nombreVentas, precioVentas, nroVentas, fechaVentas)
        dialog_info(base, "Informacion", "Los datos fueron actualizados")
        actualizarTreeView()

        texboxIdVentas.delete(0, END)
        texboxNombreVentas.delete(0, END)
        texboxPrecioVentas.delete(0, END)
        texboxNroVentas.delete(0, END)
        texboxFechaVentas.delete(0, END)
    except ValueError as error:
        print("Error al modificar los datos {}".format(error))


def eliminarRegistros():
    """Elimina la venta indicada."""
    global texboxIdVentas, texboxNombreVentas, texboxPrecioVentas, texboxNroVentas
    try:
        if texboxIdVentas is None:
            print("Los widgets no estan inicializados")
            return
        IdVentas = texboxIdVentas.get().strip()
        if not IdVentas:
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return
        Ventas.eliminarVentas(IdVentas)
        dialog_info(base, "Informacion", "Los datos fueron eliminados")

        actualizarTreeView()

        texboxIdVentas.delete(0, END)
        texboxNombreVentas.delete(0, END)
        texboxPrecioVentas.delete(0, END)
        texboxNroVentas.delete(0, END)
        texboxFechaVentas.delete(0, END)
    except ValueError as error:
        print("Error al eliminar los datos {}".format(error))


if __name__ == "__main__":
    ventasFormulario()
    tk.mainloop()
