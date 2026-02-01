"""Administración básica de usuarios."""

import tkinter as tk
from Dialogs import dialog_confirm, dialog_error
from Conexion import cconexion
from Theme import (
    BG_MAIN,
    BG_CARD,
    BG_BUTTON,
    BG_BUTTON_HOVER,
    ACCENT,
    ACCENT_HOVER,
    FG_TEXT,
    FG_MUTED,
    BORDER,
    FONT_TITLE,
    FONT_BUTTON,
    apply_chrome,
)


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


def admin_usuarios():
    """Ventana para listar y eliminar usuarios."""
    win = tk.Toplevel()
    apply_chrome(win, "StockARG", 640, 440)

    card = tk.Frame(
        win,
        bg=BG_CARD,
        padx=16,
        pady=16,
        highlightbackground=BORDER,
        highlightthickness=1
    )
    card.pack(padx=16, pady=16, fill="both", expand=True)

    tk.Label(
        card,
        text="Administracion de Usuarios",
        bg=BG_CARD,
        fg=FG_TEXT,
        font=FONT_TITLE
    ).pack(anchor="w", pady=(0, 10))

    tk.Label(
        card,
        text="Selecciona un usuario para eliminarlo",
        bg=BG_CARD,
        fg=FG_MUTED,
        font=("Segoe UI", 9)
    ).pack(anchor="w", pady=(0, 10))

    listbox = tk.Listbox(
        card,
        width=90,
        height=14,
        bg=BG_MAIN,
        fg=FG_TEXT,
        selectbackground=ACCENT,
        selectforeground=FG_TEXT,
        highlightbackground=BORDER,
        highlightthickness=1,
        relief="flat"
    )
    listbox.pack(fill="both", expand=True, pady=(0, 12))

    def cargar_usuarios():
        listbox.delete(0, tk.END)

        cone = cconexion.cconexionBaseDeDatos()
        cursor = cone.cursor()

        cursor.execute("""
            SELECT id, email, verificado, es_admin
            FROM usuarios_login
        """)

        for u in cursor.fetchall():
            texto = f"ID:{u[0]} | {u[1]} | Verificado:{u[2]} | Admin:{u[3]}"
            listbox.insert(tk.END, texto)

        cone.close()

    def eliminar_usuario():
        seleccion = listbox.curselection()
        if not seleccion:
            dialog_error(win, "Atencion", "Selecciona un usuario")
            return

        user_id = listbox.get(seleccion[0]).split("|")[0].replace("ID:", "").strip()

        if dialog_confirm(win, "Confirmar", "Eliminar usuario definitivamente?"):
            cone = cconexion.cconexionBaseDeDatos()
            cursor = cone.cursor()

            cursor.execute(
                "DELETE FROM usuarios_login WHERE id=%s",
                (user_id,)
            )

            cone.commit()
            cone.close()

            cargar_usuarios()

    btn_row = tk.Frame(card, bg=BG_CARD)
    btn_row.pack(fill="x")

    dark_button(btn_row, "Eliminar usuario", eliminar_usuario, primary=True).pack(
        side="right",
        padx=2,
        ipady=6,
        ipadx=8
    )

    cargar_usuarios()
