"""Módulo de clientes: datos y UI."""

from Conexion import cconexion
import mysql.connector


class CClientes:
    @staticmethod
    def mostrarClientes():
        """Obtiene lista de clientes."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return []
            cursor = cone.cursor()
            cursor.execute("select * from usuarios;")
            miResultado = cursor.fetchall()
            cone.commit()
            cone.close()
            return miResultado
        except mysql.connector.Error as error:
            print("Error de mostrar datos{}".format(error))

    def ingresarClientes(idUsuario, nombres, apellidos, sexo):
        """Inserta un cliente en la base."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "insert into usuarios values(%s,%s,%s,%s)"
            valores = (idUsuario, nombres, apellidos, sexo)
            cursor.execute(sql, valores)
            cone.commit()
            print(cursor.rowcount, "Registro ingresado")
            cone.close()
        except mysql.connector.Error as error:
            print("Error de ingreso ingreso de datos{}".format(error))

    def modificarClientes(idUsuario, nombres, apellidos, sexo):
        """Actualiza un cliente existente."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "UPDATE usuarios set usuarios.nombres =%s, usuarios.apellidos =%s, usuarios.sexo =%s Where usuarios.id =%s;"
            valores = (nombres, apellidos, sexo, idUsuario)
            cursor.execute(sql, valores)
            cone.commit()
            print(cursor.rowcount, "Registro actualizado")
            cone.close()
        except mysql.connector.Error as error:
            print("Error de ingreso ingreso de datos{}".format(error))

    def eliminarClientes(idUsuario):
        """Elimina un cliente por ID."""
        try:
            cone = cconexion.cconexionBaseDeDatos()
            if cone is None:
                return False
            cursor = cone.cursor()
            sql = "DELETE from usuarios WHERE usuarios.id=%s;"
            valores = (idUsuario,)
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


class FormularioClientes:
    global texboxId
    texboxId = None

    global texboxNombre
    texboxNombre = None

    global texboxApellido
    texboxApellido = None

    global base
    base = None

    global combo
    combo = None

    global groupbox
    groupbox = None

    global tree
    tree = None

    import tkinter as tk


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


def clientesFormulario():
    """Construye la ventana de clientes."""
    global texboxId
    global texboxNombre
    global texboxApellido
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
            text="Datos de los clientes",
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

        labelId = Label(groupbox, text="Id Cliente:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        labelId.grid(row=0, column=0, sticky="w", pady=4)
        texboxId = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxId.grid(row=0, column=1, pady=4, ipadx=6, ipady=4)

        labelNombre = Label(groupbox, text="Nombre:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        labelNombre.grid(row=1, column=0, sticky="w", pady=4)
        texboxNombre = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxNombre.grid(row=1, column=1, pady=4, ipadx=6, ipady=4)

        labelApellido = Label(groupbox, text="Apellido:", width=15, font=FONT_LABEL, bg=BG_CARD, fg=FG_MUTED)
        labelApellido.grid(row=2, column=0, sticky="w", pady=4)
        texboxApellido = Entry(groupbox, bg=BG_INPUT, fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat", font=FONT_INPUT)
        texboxApellido.grid(row=2, column=1, pady=4, ipadx=6, ipady=4)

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
            text="Lista de clientes",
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
            columns=("Id Cliente", "Nombre", "Apellido", "Sexo"),
            show="headings",
            height=8,
            style="Dark.Treeview"
        )
        tree.column("# 1", anchor=CENTER)
        tree.heading("# 1", text="Id Cliente")
        tree.column("# 2", anchor=CENTER)
        tree.heading("# 2", text="Nombre")
        tree.column("# 3", anchor=CENTER)
        tree.heading("# 3", text="Apellido")
        tree.column("# 4", anchor=CENTER)
        tree.heading("# 4", text="Sexo")

        for row in CClientes.mostrarClientes():
            tree.insert("", "end", values=row)

        tree.bind("<<TreeviewSelect>>", seleccionarRegistro)
        tree.pack(fill="both", expand=True)
        return
    except ValueError as error:
        print("Error al mostrar la interfaz, error: {}".format(error))


def guardarRegistros():
    """Guarda un cliente nuevo."""
    global texboxId, texboxNombre, texboxApellido, combo, groupbox
    try:
        if texboxId is None or texboxNombre is None or texboxApellido is None or combo is None:
            print("Los widgets no estan inicializados")
            return
        idUsuario = texboxId.get().strip()
        nombre = texboxNombre.get().strip()
        apellido = texboxApellido.get().strip()
        sexo = combo.get().strip()
        if not all([idUsuario, nombre, apellido, sexo]):
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return
        CClientes.ingresarClientes(idUsuario, nombre, apellido, sexo)
        dialog_info(base, "Informacion", "Los datos fueron guardados")

        actualizarTreeView()

        texboxNombre.delete(0, END)
        texboxApellido.delete(0, END)
    except ValueError as error:
        print("Error al ingresar los datos {}".format(error))


def actualizarTreeView():
    """Refresca el listado de clientes."""
    global tree
    try:
        tree.delete(*tree.get_children())
        for row in CClientes.mostrarClientes():
            tree.insert("", "end", values=row)
    except ValueError as error:
        print("Error al acutalizar la tabla{}".format(error))


def seleccionarRegistro(event):
    """Carga la fila seleccionada en el formulario."""
    try:
        itemSeleccionado = tree.focus()
        if itemSeleccionado:
            values = tree.item(itemSeleccionado)['values']

            texboxId.delete(0, END)
            texboxId.insert(0, values[0])
            texboxNombre.delete(0, END)
            texboxNombre.insert(0, values[1])
            texboxApellido.delete(0, END)
            texboxApellido.insert(0, values[2])
            combo.set(values[3])
    except ValueError as error:
        print("Error al seleccionar registro{}".format(error))


def modificarRegistros():
    """Edita un cliente existente."""
    global texboxId, texboxNombre, texboxApellido, combo, groupbox
    try:
        if texboxId is None or texboxNombre is None or texboxApellido is None or combo is None:
            print("Los widgets no estan inicializados")
            return
        idUsuario = texboxId.get().strip()
        nombre = texboxNombre.get().strip()
        apellido = texboxApellido.get().strip()
        sexo = combo.get().strip()
        if not all([idUsuario, nombre, apellido, sexo]):
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return
        CClientes.modificarClientes(idUsuario, nombre, apellido, sexo, )
        dialog_info(base, "Informacion", "Los datos fueron actualizados")

        actualizarTreeView()

        texboxId.delete(0, END)
        texboxNombre.delete(0, END)
        texboxApellido.delete(0, END)
    except ValueError as error:
        print("Error al modificar los datos {}".format(error))


def eliminarRegistros():
    """Elimina el cliente indicado."""
    global texboxId, texboxNombre, texboxApellido
    try:
        if texboxId is None:
            print("Los widgets no estan inicializados")
            return
        idUsuario = texboxId.get().strip()
        if not idUsuario:
            dialog_error(base, "Error", "Por favor completar todos los campos")
            return
        CClientes.eliminarClientes(idUsuario)
        dialog_info(base, "Informacion", "Los datos fueron eliminados")

        actualizarTreeView()

        texboxId.delete(0, END)
        texboxNombre.delete(0, END)
        texboxApellido.delete(0, END)
    except ValueError as error:
        print("Error al eliminar los datos {}".format(error))


if __name__ == "__main__":
    clientesFormulario()
    tk.mainloop()
