"""Módulo de proveedores: datos y UI."""

from Conexion import cconexion
import mysql.connector


class Proveedores:
    @staticmethod
    def mostrarProveedores():
        """Obtiene lista de proveedores."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return []
            cursor = cone.cursor()
            cursor.execute("select * from proveedores;")
            miResultado = cursor.fetchall()
            cone.commit()
            cone.close()
            return miResultado
        except mysql.connector.Error as error:
            print("Error de mostrar datos{}".format(error))

    def ingresarProveedores(idUsuario, nombres, apellidos, sexo):
        """Inserta un proveedor en la base."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "insert into proveedores values(%s,%s,%s,%s)"
            valores = (idUsuario, nombres, apellidos, sexo)
            cursor.execute(sql, valores)
            cone.commit()
            print(cursor.rowcount, "Registro ingresado")
            cone.close()
        except mysql.connector.Error as error:
            print("Error de ingreso ingreso de datos{}".format(error))

    def modificarProveedores(idUsuarioproveedores, nombresproveedores, apellidosproveedores, sexo):
        """Actualiza un proveedor existente."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "UPDATE proveedores set proveedores.nombres =%s, proveedores.apellidos =%s, proveedores.sexo =%s Where proveedores.id =%s;"
            valores = (nombresproveedores, apellidosproveedores, sexo, idUsuarioproveedores)
            cursor.execute(sql, valores)
            cone.commit()
            print(cursor.rowcount, "Registro actualizado")
            cone.close()
        except mysql.connector.Error as error:
            print("Error de ingreso ingreso de datos{}".format(error))

    def eliminarProveedores(idUsuarioproveedores):
        """Elimina un proveedor por ID."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "DELETE from proveedores WHERE proveedores.id=%s;"
            valores = (idUsuarioproveedores,)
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


class FormularioProveedores:
    global texboxIdproveedores
    texboxIdproveedores = None

    global texboxNombreproveedores
    texboxNombreproveedores = None

    global texboxApellidoproveedores
    texboxApellidoproveedores = None

    global base
    base = None

    global combo
    combo = None

    global groupbox
    groupbox = None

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


def proveedoresFormulario():
    """Construye la ventana de proveedores."""
    global texboxIdproveedores
    global texboxNombreproveedores
    global texboxApellidoproveedores
    global groupbox
    global tree
    global combo
    global base

    try:
        base = Toplevel()
        apply_chrome(base, "StockARG", 1200, 460)
        apply_ttk_style(base)

        content = tk.Frame(base, bg=BG_MAIN)
        content.pack(fill="both", expand=True)

        groupbox = LabelFrame(
            content,
            text="Datos de los proveedores",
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

        labelIdproveedores = Label(groupbox, text="Id Proveedor:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        labelIdproveedores.grid(row=0, column=0, sticky="w", pady=4)
        texboxIdproveedores = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxIdproveedores.grid(row=0, column=1, pady=4, ipadx=6, ipady=4)

        labelNombreproveedores = Label(groupbox, text="Nombre:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        labelNombreproveedores.grid(row=1, column=0, sticky="w", pady=4)
        texboxNombreproveedores = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxNombreproveedores.grid(row=1, column=1, pady=4, ipadx=6, ipady=4)

        labelApellidoproveedores = Label(groupbox, text="Apellido:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        labelApellidoproveedores.grid(row=2, column=0, sticky="w", pady=4)
        texboxApellidoproveedores = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxApellidoproveedores.grid(row=2, column=1, pady=4, ipadx=6, ipady=4)

        labelSexo = Label(groupbox, text="Sexo:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        labelSexo.grid(row=3, column=0, sticky="w", pady=4)
        seleccionSexo = tk.StringVar()
        combo = ttk.Combobox(
            groupbox,
            values=["Masculino", "Femenino"],
            textvariable=seleccionSexo,
            style="Dark.TCombobox"
        )
        combo.grid(row=3, column=1, pady=4, ipadx=6, ipady=2, sticky="ew")
        seleccionSexo.set("Masculino")

        btn_row = tk.Frame(groupbox, bg=BG_CARD)
        btn_row.grid(row=4, column=0, columnspan=2, pady=(10, 0))

        dark_button(btn_row, "Guardar", guardarRegistros, primary=True).grid(row=0, column=0, padx=6, ipady=4, ipadx=8)
        dark_button(btn_row, "Editar", modificarRegistros).grid(row=0, column=1, padx=6, ipady=4, ipadx=8)
        dark_button(btn_row, "Eliminar", eliminarRegistros).grid(row=0, column=2, padx=6, ipady=4, ipadx=8)

        groupbox = LabelFrame(
            content,
            text="Lista de proveedores",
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
            columns=("Id Proveedor", "Nombre", "Apellido", "Sexo"),
            show="headings",
            height=8,
            style="Dark.Treeview"
        )
        tree.column("# 1", anchor=CENTER)
        tree.heading("# 1", text="Id Proveedor")
        tree.column("# 2", anchor=CENTER)
        tree.heading("# 2", text="Nombre")
        tree.column("# 3", anchor=CENTER)
        tree.heading("# 3", text="Apellido")
        tree.column("# 4", anchor=CENTER)
        tree.heading("# 4", text="Sexo")

        for row in Proveedores.mostrarProveedores():
            tree.insert("", "end", values=row)

        tree.bind("<<TreeviewSelect>>", seleccionarRegistro)
        tree.pack(fill="both", expand=True)
        return
    except ValueError as error:
        print("Error al mostrar la interfaz, error: {}".format(error))


def guardarRegistros():
    """Guarda un proveedor nuevo."""
    global texboxIdproveedores, texboxNombreproveedores, texboxApellidoproveedores, combo, groupbox
    try:
        if texboxIdproveedores is None or texboxNombreproveedores is None or texboxApellidoproveedores is None or combo is None:
            print("Los widgets no estan inicializados")
            return
        idUsuarioproveedores = texboxIdproveedores.get().strip()
        nombreproveedores = texboxNombreproveedores.get().strip()
        apellidoproveedores = texboxApellidoproveedores.get().strip()
        sexo = combo.get().strip()
        if not all([idUsuarioproveedores, nombreproveedores, apellidoproveedores, sexo]):
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return
        Proveedores.ingresarProveedores(idUsuarioproveedores, nombreproveedores, apellidoproveedores, sexo)
        dialog_info(base, "Informacion", "Los datos fueron guardados")

        actualizarTreeView()

        texboxNombreproveedores.delete(0, END)
        texboxApellidoproveedores.delete(0, END)
    except ValueError as error:
        print("Error al ingresar los datos {}".format(error))


def actualizarTreeView():
    """Refresca el listado de proveedores."""
    global tree
    try:
        tree.delete(*tree.get_children())
        for row in Proveedores.mostrarProveedores():
            tree.insert("", "end", values=row)
    except ValueError as error:
        print("Error al acutalizar la tabla{}".format(error))


def seleccionarRegistro(event):
    """Carga la fila seleccionada en el formulario."""
    try:
        itemSeleccionado = tree.focus()
        if itemSeleccionado:
            values = tree.item(itemSeleccionado)['values']

            texboxIdproveedores.delete(0, END)
            texboxIdproveedores.insert(0, values[0])
            texboxNombreproveedores.delete(0, END)
            texboxNombreproveedores.insert(0, values[1])
            texboxApellidoproveedores.delete(0, END)
            texboxApellidoproveedores.insert(0, values[2])
            combo.set(values[3])
    except ValueError as error:
        print("Error al seleccionar registro{}".format(error))


def modificarRegistros():
    """Edita un proveedor existente."""
    global texboxIdproveedores, texboxNombreproveedores, texboxApellidoproveedores, combo, groupbox
    try:
        if texboxIdproveedores is None or texboxNombreproveedores is None or texboxApellidoproveedores is None or combo is None:
            print("Los widgets no estan inicializados")
            return
        idUsuarioproveedores = texboxIdproveedores.get().strip()
        nombreproveedores = texboxNombreproveedores.get().strip()
        apellidoproveedores = texboxApellidoproveedores.get().strip()
        sexo = combo.get().strip()
        if not all([idUsuarioproveedores, nombreproveedores, apellidoproveedores, sexo]):
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return
        Proveedores.modificarProveedores(idUsuarioproveedores, nombreproveedores, apellidoproveedores, sexo, )
        dialog_info(base, "Informacion", "Los datos fueron actualizados")

        actualizarTreeView()

        texboxIdproveedores.delete(0, END)
        texboxNombreproveedores.delete(0, END)
        texboxApellidoproveedores.delete(0, END)
    except ValueError as error:
        print("Error al modificar los datos {}".format(error))


def eliminarRegistros():
    """Elimina el proveedor indicado."""
    global texboxIdproveedores, texboxNombreproveedores, texboxApellidoproveedores
    try:
        if texboxIdproveedores is None:
            print("Los widgets no estan inicializados")
            return
        idUsuarioproveedores = texboxIdproveedores.get().strip()
        if not idUsuarioproveedores:
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return
        Proveedores.eliminarProveedores(idUsuarioproveedores)
        dialog_info(base, "Informacion", "Los datos fueron eliminados")

        actualizarTreeView()

        texboxIdproveedores.delete(0, END)
        texboxNombreproveedores.delete(0, END)
        texboxApellidoproveedores.delete(0, END)
    except ValueError as error:
        print("Error al eliminar los datos {}".format(error))


if __name__ == "__main__":
    proveedoresFormulario()
    tk.mainloop()
