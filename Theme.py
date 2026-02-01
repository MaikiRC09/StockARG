"""Tema visual compartido para la UI."""

import tkinter as tk
from tkinter import ttk

BG_MAIN = "#0b0f14"
BG_CARD = "#121826"
BG_GRADIENT = "#1a2233"
BG_INPUT = "#1a2030"
BG_BUTTON = "#1f2937"
BG_BUTTON_HOVER = "#273449"

ACCENT = "#2563eb"
ACCENT_HOVER = "#1d4ed8"

FG_TEXT = "#e5e7eb"
FG_MUTED = "#9ca3af"
INPUT_LINE = "#334155"
BORDER = "#1f2937"

TITLE_BG = "#010413"

CLOSE_BG_NORMAL = TITLE_BG
CLOSE_BG_HOVER = "#7f1d1d"
CLOSE_BG_ACTIVE = "#991b1b"
CLOSE_FG = "#e5e7eb"

BTN_DANGER = "#dc2626"
BTN_DANGER_HOVER = "#b91c1c"

FONT_BODY = ("Segoe UI", 10)
FONT_LABEL = ("Segoe UI", 10, "bold")
FONT_INPUT = ("Segoe UI", 10)
FONT_BUTTON = ("Segoe UI", 10, "bold")
FONT_TITLE = ("Segoe UI", 14, "bold")
FONT_TITLEBAR = ("Segoe UI", 10, "bold")


def apply_chrome(root, title_text, width, height):
    """Aplica barra superior custom y comportamiento de arrastre/cierre."""
    root.overrideredirect(True)
    root.resizable(False, False)
    root.configure(bg=BG_MAIN)
    root.geometry(f"{width}x{height}")

    title_bar = tk.Frame(root, bg=TITLE_BG, height=38)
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
        text=title_text,
        bg=TITLE_BG,
        fg=FG_TEXT,
        font=FONT_TITLEBAR
    )
    title_label.pack(side="left", padx=12)
    title_label.bind("<Button-1>", start_move)
    title_label.bind("<B1-Motion>", do_move)

    btn_close = tk.Label(
        title_bar,
        text="x",
        bg=CLOSE_BG_NORMAL,
        fg=CLOSE_FG,
        font=FONT_TITLEBAR,
        cursor="hand2",
        width=3
    )
    btn_close.pack(side="right")

    def close_hover(_):
        btn_close.config(bg=CLOSE_BG_HOVER)

    def close_leave(_):
        btn_close.config(bg=CLOSE_BG_NORMAL)

    def close_press(_):
        btn_close.config(bg=CLOSE_BG_ACTIVE)

    def close_release(_):
        root.destroy()

    btn_close.bind("<Enter>", close_hover)
    btn_close.bind("<Leave>", close_leave)
    btn_close.bind("<ButtonPress-1>", close_press)
    btn_close.bind("<ButtonRelease-1>", close_release)

    return title_bar


def apply_ttk_style(root):
    """Configura estilos ttk en modo oscuro."""
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except Exception:
        pass

    style.configure(
        "Dark.TFrame",
        background=BG_MAIN
    )
    style.configure(
        "Dark.Treeview",
        background=BG_CARD,
        fieldbackground=BG_CARD,
        foreground=FG_TEXT,
        bordercolor=BORDER,
        lightcolor=BORDER,
        darkcolor=BORDER,
        rowheight=24
    )
    style.map(
        "Dark.Treeview",
        background=[("selected", ACCENT)],
        foreground=[("selected", FG_TEXT)]
    )
    style.configure(
        "Dark.Treeview.Heading",
        background=BG_BUTTON,
        foreground=FG_TEXT,
        relief="flat",
        font=("Segoe UI", 9, "bold")
    )
    style.map(
        "Dark.Treeview.Heading",
        background=[("active", BG_BUTTON_HOVER)]
    )
    style.configure(
        "Dark.TCombobox",
        fieldbackground=BG_CARD,
        background=BG_CARD,
        foreground=FG_TEXT,
        arrowcolor=FG_MUTED
    )
    style.map(
        "Dark.TCombobox",
        fieldbackground=[("readonly", BG_CARD), ("active", BG_CARD)],
        foreground=[("readonly", FG_TEXT)],
        arrowcolor=[("active", FG_TEXT)]
    )
    # Combobox dropdown list colors
    try:
        root.option_add("*TCombobox*Listbox.background", BG_CARD)
        root.option_add("*TCombobox*Listbox.foreground", FG_TEXT)
        root.option_add("*TCombobox*Listbox.selectBackground", ACCENT)
        root.option_add("*TCombobox*Listbox.selectForeground", FG_TEXT)
    except Exception:
        pass
