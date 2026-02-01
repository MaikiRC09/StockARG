"""Menú principal de navegación."""

import tkinter as tk
import os
try:
    from PIL import Image, ImageTk
    _PIL_OK = True
except Exception:
    _PIL_OK = False
import Clientes
import Proveedores
import Productos
import Ventas
import Sesion
from AdminUsuarios import admin_usuarios
from SesionPersistente import cerrar_sesion
from Dialogs import centrar_ventana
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
    TITLE_BG,
    CLOSE_BG_NORMAL,
    CLOSE_BG_HOVER,
    CLOSE_BG_ACTIVE,
    CLOSE_FG,
    BTN_DANGER,
    BTN_DANGER_HOVER,
)
root = None


def dark_button(parent, text, command, primary=False, variant=None):
    """Botón oscuro con hover y variantes."""
    if variant == "danger":
        bg = BTN_DANGER
        hover = BTN_DANGER_HOVER
    else:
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
        font=("Segoe UI", 12, "bold" if primary or variant == "danger" else "normal"),
        cursor="hand2",
        relief="flat"
    )

    def on_enter(e):
        btn.configure(bg=hover)

    def on_leave(e):
        btn.configure(bg=bg)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

    return btn


def menu_item(parent, title, subtitle, command, icon_img, accent=False, danger=False):
    """Crea un item de menú clickeable con icono."""
    if danger:
        bg = BTN_DANGER
        hover = BTN_DANGER_HOVER
        icon_bg = BTN_DANGER
    else:
        bg = BG_BUTTON
        hover = BG_BUTTON_HOVER
        icon_bg = ACCENT if accent else BG_BUTTON

    wrapper = tk.Frame(parent, bg=bg, highlightbackground=BORDER, highlightthickness=1)
    wrapper.pack(fill="x", pady=(0, 12))

    icon_wrap = tk.Frame(wrapper, bg=icon_bg, width=40, height=40)
    icon_wrap.pack_propagate(False)
    icon_wrap.pack(side="left", padx=12, pady=12)

    icon = tk.Label(
        icon_wrap,
        image=icon_img,
        bg=icon_bg
    )
    icon.pack(expand=True)

    text_box = tk.Frame(wrapper, bg=bg)
    text_box.pack(side="left", fill="x", expand=True, padx=(0, 12), pady=12)

    tk.Label(
        text_box,
        text=title,
        bg=bg,
        fg=FG_TEXT,
        font=("Segoe UI", 11, "bold")
    ).pack(anchor="w")

    tk.Label(
        text_box,
        text=subtitle,
        bg=bg,
        fg=FG_MUTED,
        font=("Segoe UI", 9)
    ).pack(anchor="w")

    def on_enter(_):
        wrapper.config(bg=hover)
        text_box.config(bg=hover)

    def on_leave(_):
        wrapper.config(bg=bg)
        text_box.config(bg=bg)

    def on_click(_):
        command()

    for widget in (wrapper, icon, text_box):
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)
        widget.bind("<Button-1>", on_click)
    for child in text_box.winfo_children():
        child.bind("<Enter>", on_enter)
        child.bind("<Leave>", on_leave)
        child.bind("<Button-1>", on_click)

    return wrapper


def load_icon(path, target_h=22):
    """Carga y redimensiona un icono."""
    if _PIL_OK:
        img = Image.open(path)
        if img.height > target_h:
            ratio = target_h / img.height
            new_w = max(1, int(img.width * ratio))
            img = img.resize((new_w, target_h), Image.LANCZOS)
        return ImageTk.PhotoImage(img)

    img = tk.PhotoImage(file=path)
    if img.height() > target_h:
        factor = max(1, int(round(img.height() / target_h)))
        img = img.subsample(factor, factor)
    return img


def draw_gradient(canvas, color1, color2):
    """Dibuja un gradiente vertical en el canvas."""
    canvas.delete("gradient")
    w = canvas.winfo_width()
    h = canvas.winfo_height()
    if w <= 1 or h <= 1:
        return

    r1, g1, b1 = [v // 256 for v in canvas.winfo_rgb(color1)]
    r2, g2, b2 = [v // 256 for v in canvas.winfo_rgb(color2)]

    for y in range(h):
        ratio = y / (h - 1)
        r = int(r1 + (r2 - r1) * ratio)
        g = int(g1 + (g2 - g1) * ratio)
        b = int(b1 + (b2 - b1) * ratio)
        color = f"#{r:02x}{g:02x}{b:02x}"
        canvas.create_line(0, y, w, y, fill=color, tags="gradient")

    canvas.lower("gradient")


def cerrar_sesion_menu():
    """Cierra sesión y vuelve al login."""
    from SesionPersistente import cerrar_sesion
    from Login import login

    cerrar_sesion()
    root.destroy()
    login()



def crear_menu():
    """Construye la ventana principal del menú."""
    global root
    root = tk.Tk()
    root.overrideredirect(True)
    centrar_ventana(root, 680, 760)
    root.resizable(False, False)
    root.configure(bg=BG_MAIN)

    gradient = tk.Canvas(root, highlightthickness=0, bd=0)
    gradient.place(x=0, y=0, relwidth=1, relheight=1)
    root.bind("<Configure>", lambda e: draw_gradient(gradient, BG_MAIN, BG_CARD))

    # Top bar
    title_bar = tk.Frame(root, bg=TITLE_BG, height=42)
    title_bar.pack(fill="x")

    def start_move(e):
        root._x = e.x_root
        root._y = e.y_root

    def do_move(e):
        x = root.winfo_x() + (e.x_root - root._x)
        y = root.winfo_y() + (e.y_root - root._y)
        root.geometry(f"+{x}+{y}")
        root._x = e.x_root
        root._y = e.y_root

    title_bar.bind("<Button-1>", start_move)
    title_bar.bind("<B1-Motion>", do_move)

    title_label = tk.Label(
        title_bar,
        text="StockARG",
        bg=TITLE_BG,
        fg=FG_TEXT,
        font=("Segoe UI", 11, "bold")
    )
    title_label.pack(side="left", padx=12)
    title_label.bind("<Button-1>", start_move)
    title_label.bind("<B1-Motion>", do_move)

    btn_close = tk.Label(
        title_bar,
        text="x",
        bg=CLOSE_BG_NORMAL,
        fg=CLOSE_FG,
        font=("Segoe UI", 12, "bold"),
        cursor="hand2",
        width=3
    )
    btn_close.pack(side="right")

    def close_hover(e):
        btn_close.config(bg=CLOSE_BG_HOVER)

    def close_leave(e):
        btn_close.config(bg=CLOSE_BG_NORMAL)

    def close_press(e):
        btn_close.config(bg=CLOSE_BG_ACTIVE)

    def close_release(e):
        root.destroy()

    btn_close.bind("<Enter>", close_hover)
    btn_close.bind("<Leave>", close_leave)
    btn_close.bind("<ButtonPress-1>", close_press)
    btn_close.bind("<ButtonRelease-1>", close_release)

    content = tk.Frame(root, bg=BG_MAIN)
    content.pack(fill="both", expand=True)

    card = tk.Frame(
        content,
        bg=BG_CARD,
        padx=34,
        pady=30,
        highlightbackground=BORDER,
        highlightthickness=1
    )
    card.place(relx=0.5, rely=0.5, anchor="center")

    encabezado = tk.Label(
        card,
        text="Menu Principal",
        font=("Segoe UI", 18, "bold"),
        bg=BG_CARD,
        fg=FG_TEXT
    )
    encabezado.pack(pady=(0, 4))

    sub = tk.Label(
        card,
        text="Elegi una seccion para continuar",
        font=("Segoe UI", 9),
        bg=BG_CARD,
        fg=FG_MUTED
    )
    sub.pack(pady=(0, 18))

    base_dir = os.path.dirname(os.path.abspath(__file__))
    icons = {
        "admin": load_icon(os.path.join(base_dir, "Assets", "administrar-usuario.png"), target_h=28),
        "clientes": load_icon(os.path.join(base_dir, "Assets", "cliente.png"), target_h=28),
        "proveedores": load_icon(os.path.join(base_dir, "Assets", "proveedor.png"), target_h=28),
        "productos": load_icon(os.path.join(base_dir, "Assets", "producto.png"), target_h=28),
        "ventas": load_icon(os.path.join(base_dir, "Assets", "venta.png"), target_h=28),
        "cerrar": load_icon(os.path.join(base_dir, "Assets", "cerrar-sesion.png"), target_h=28),
    }
    root._menu_icons = list(icons.values())

    if Sesion.usuario_actual and Sesion.usuario_actual.get("es_admin"):
        menu_item(
            card,
            "Administrar usuarios",
            "Altas, bajas y permisos",
            admin_usuarios,
            icons["admin"],
            danger=True
        )

    menu_item(
        card,
        "Clientes",
        "Gestion de clientes y contactos",
        Clientes.clientesFormulario,
        icons["clientes"],
        accent=True
    )

    menu_item(
        card,
        "Proveedores",
        "ABM de proveedores y datos",
        Proveedores.proveedoresFormulario,
        icons["proveedores"],
        accent=True
    )

    menu_item(
        card,
        "Productos",
        "Stock, precios y catalogo",
        Productos.productosFormulario,
        icons["productos"],
        accent=True
    )

    menu_item(
        card,
        "Ventas",
        "Registrar y consultar ventas",
        Ventas.ventasFormulario,
        icons["ventas"],
        accent=True
    )

    menu_item(
        card,
        "Cerrar sesion",
        "Salir de la cuenta actual",
        cerrar_sesion_menu,
        icons["cerrar"],
        danger=True
    )

    root.mainloop()


if __name__ == "__main__":
    crear_menu()
    print(">>> Menu.py ejecutandose directamente")
