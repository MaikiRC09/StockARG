"""Módulo de productos: datos y UI."""

from Conexion import cconexion
import mysql.connector


class Productos:
    @staticmethod
    def mostrarProductos():
        """Obtiene lista de productos."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return []
            cursor = cone.cursor()
            cursor.execute("select * from productos;")
            miResultado = cursor.fetchall()
            cone.commit()
            cone.close()
            return miResultado
        except mysql.connector.Error as error:
            print("Error de mostrar datos{}".format(error))

    def ingresarProductos(idProductos, nombresProductos, precioProductos):
        """Inserta un producto en la base."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "insert into productos values(%s,%s,%s)"
            valores = (idProductos, nombresProductos, precioProductos)
            cursor.execute(sql, valores)
            cone.commit()
            print(cursor.rowcount, "Registro ingresado")
            cone.close()
        except mysql.connector.Error as error:
            print("Error de ingreso ingreso de datos{}".format(error))

    def modificarProductos(idProductos, nombresProductos, precioProductos):
        """Actualiza un producto existente."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "UPDATE productos set productos.nombre =%s, productos.precio =%s Where productos.id =%s;"
            valores = (nombresProductos, precioProductos, idProductos)
            cursor.execute(sql, valores)
            cone.commit()
            print(cursor.rowcount, "Registro actualizado")
            cone.close()
        except mysql.connector.Error as error:
            print("Error de ingreso ingreso de datos{}".format(error))

    def eliminarProductos(idProductos):
        """Elimina un producto por ID."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "DELETE from productos WHERE productos.id=%s;"
            valores = (idProductos,)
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


class FormularioProductos:
    global texboxIdproductos
    texboxIdproductos = None

    global texboxNombreproductos
    texboxNombreproductos = None

    global texboxPrecioproductos
    texboxPrecioproductos = None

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


def productosFormulario():
    """Construye la ventana de productos."""
    global texboxIdproductos
    global texboxNombreproductos
    global texboxPrecioproductos
    global tree
    global base

    try:
        base = Toplevel()
        apply_chrome(base, "StockARG", 1200, 460)
        apply_ttk_style(base)

        content = tk.Frame(base, bg=BG_MAIN)
        content.pack(fill="both", expand=True)

        groupbox = LabelFrame(
            content,
            text="Datos de los Productos",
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

        texboxIdproductos_label = Label(groupbox, text="Id Producto:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        texboxIdproductos_label.grid(row=0, column=0, sticky="w", pady=4)
        texboxIdproductos = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxIdproductos.grid(row=0, column=1, pady=4, ipadx=6, ipady=4)

        texboxNombreproductos_label = Label(groupbox, text="Nombre:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        texboxNombreproductos_label.grid(row=1, column=0, sticky="w", pady=4)
        texboxNombreproductos = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxNombreproductos.grid(row=1, column=1, pady=4, ipadx=6, ipady=4)

        texboxPrecioproductos_label = Label(groupbox, text="Precio:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        texboxPrecioproductos_label.grid(row=2, column=0, sticky="w", pady=4)
        texboxPrecioproductos = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxPrecioproductos.grid(row=2, column=1, pady=4, ipadx=6, ipady=4)

        btn_row = tk.Frame(groupbox, bg=BG_CARD)
        btn_row.grid(row=4, column=0, columnspan=2, pady=(10, 0))

        dark_button(btn_row, "Guardar", guardarRegistros, primary=True).grid(row=0, column=0, padx=6, ipady=4, ipadx=8)
        dark_button(btn_row, "Editar", modificarRegistros).grid(row=0, column=1, padx=6, ipady=4, ipadx=8)
        dark_button(btn_row, "Eliminar", eliminarRegistros).grid(row=0, column=2, padx=6, ipady=4, ipadx=8)

        groupbox = LabelFrame(
            content,
            text="Lista de Productos",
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
            columns=("Id Producto", "Nombre", "Precio"),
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

        for row in Productos.mostrarProductos():
            tree.insert("", "end", values=row)

        tree.bind("<<TreeviewSelect>>", seleccionarRegistro)
        tree.pack(fill="both", expand=True)
        return
    except ValueError as error:
        print("Error al mostrar la interfaz, error: {}".format(error))


def guardarRegistros():
    """Guarda un producto nuevo."""
    global texboxIdproductos, texboxNombreproductos, texboxPrecioproductos
    try:
        if texboxIdproductos is None or texboxNombreproductos is None or texboxPrecioproductos is None:
            print("Los widgets no estan inicializados")
            return
        idProductos = texboxIdproductos.get().strip()
        nombreProductos = texboxNombreproductos.get().strip()
        precioProductos = texboxPrecioproductos.get().strip()
        if not all([idProductos, nombreProductos, precioProductos]):
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return

        Productos.ingresarProductos(idProductos, nombreProductos, precioProductos, )
        dialog_info(base, "Informacion", "Los datos fueron guardados")

        actualizarTreeView()

        texboxNombreproductos.delete(0, END)
        texboxPrecioproductos.delete(0, END)
    except ValueError as error:
        print("Error al ingresar los datos {}".format(error))


def actualizarTreeView():
    """Refresca el listado de productos."""
    global tree
    try:
        tree.delete(*tree.get_children())
        for row in Productos.mostrarProductos():
            tree.insert("", "end", values=row)
    except ValueError as error:
        print("Error al acutalizar la tabla{}".format(error))


def seleccionarRegistro(event):
    """Carga la fila seleccionada en el formulario."""
    try:
        itemSeleccionado = tree.focus()
        if itemSeleccionado:
            values = tree.item(itemSeleccionado)['values']

            texboxIdproductos.delete(0, END)
            texboxIdproductos.insert(0, values[0])
            texboxNombreproductos.delete(0, END)
            texboxNombreproductos.insert(0, values[1])
            texboxPrecioproductos.delete(0, END)
            texboxPrecioproductos.insert(0, values[2])
    except ValueError as error:
        print("Error al seleccionar registro{}".format(error))


def modificarRegistros():
    """Edita un producto existente."""
    global texboxIdproductos, texboxNombreproductos, texboxPrecioproductos
    try:
        if texboxIdproductos is None or texboxNombreproductos is None or texboxPrecioproductos is None:
            print("Los widgets no estan inicializados")
            return
        idproductos = texboxIdproductos.get().strip()
        nombreproductos = texboxNombreproductos.get().strip()
        precioproductos = texboxPrecioproductos.get().strip()
        if not all([idproductos, nombreproductos, precioproductos]):
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return

        Productos.modificarProductos(idproductos, nombreproductos, precioproductos, )
        dialog_info(base, "Informacion", "Los datos fueron actualizados")
        actualizarTreeView()

        texboxIdproductos.delete(0, END)
        texboxNombreproductos.delete(0, END)
        texboxPrecioproductos.delete(0, END)
    except ValueError as error:
        print("Error al modificar los datos {}".format(error))


def eliminarRegistros():
    """Elimina el producto indicado."""
    global texboxIdproductos, texboxNombreproductos, texboxPrecioproductos
    try:
        if texboxIdproductos is None:
            print("Los widgets no estan inicializados")
            return
        idProductos = texboxIdproductos.get().strip()
        if not idProductos:
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return
        Productos.eliminarProductos(idProductos)
        dialog_info(base, "Informacion", "Los datos fueron eliminados")

        actualizarTreeView()

        texboxIdproductos.delete(0, END)
        texboxNombreproductos.delete(0, END)
        texboxPrecioproductos.delete(0, END)
    except ValueError as error:
        print("Error al eliminar los datos {}".format(error))


if __name__ == "__main__":
    productosFormulario()
    tk.mainloop()
