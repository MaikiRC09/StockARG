"""Pantalla de login y registro."""

print(">>> Login.py cargado")

import os
import threading
import requests
import tkinter as tk
try:
    from PIL import Image, ImageTk
    _PIL_OK = True
except Exception:
    _PIL_OK = False

from google_auth_oauthlib.flow import InstalledAppFlow

from Utils import email_valido, password_valida, generar_codigo, hash_password
from EmailSender import enviar_codigo
from Usuarios import Usuarios
from Conexion import cconexion
from SesionPersistente import guardar_sesion
import Sesion
from Logger import log_error

from Dialogs import dialog_error, dialog_info, dialog_confirm, centrar_ventana
from Theme import (
    BG_MAIN,
    BG_CARD,
    BG_GRADIENT,
    BG_INPUT,
    BG_BUTTON,
    BG_BUTTON_HOVER,
    ACCENT,
    ACCENT_HOVER,
    FG_TEXT,
    FG_MUTED,
    INPUT_LINE,
    BORDER,
    TITLE_BG,
    CLOSE_BG_NORMAL,
    CLOSE_BG_HOVER,
    CLOSE_BG_ACTIVE,
    CLOSE_FG,
)


def centrar_ventana(win, ancho, alto):
    """Centra una ventana en pantalla."""
    win.update_idletasks()
    pantalla_ancho = win.winfo_screenwidth()
    pantalla_alto = win.winfo_screenheight()

    x = (pantalla_ancho // 2) - (ancho // 2)
    y = (pantalla_alto // 2) - (alto // 2)

    win.geometry(f"{ancho}x{alto}+{x}+{y}")


def draw_gradient(canvas, color1, color2):
    """Dibuja un gradiente vertical en un canvas."""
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
        font=("Segoe UI", 11, "bold" if primary else "normal"),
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



def dark_entry(parent):
    """Entry oscuro con estilo."""
    entry = tk.Entry(
        parent,
        bg=BG_INPUT,
        fg=FG_TEXT,
        insertbackground=FG_TEXT,
        relief="flat",
        font=("Segoe UI", 11)
    )
    entry.pack(pady=6, ipady=6, fill="x")
    return entry


def dark_entry_with_icon(parent, icon_img):
    """Entry oscuro con icono a la izquierda."""
    row = tk.Frame(parent, bg=BG_CARD)
    row.pack(fill="x", pady=8)

    icon_wrap = tk.Frame(row, bg=BG_CARD, width=30, height=30)
    icon_wrap.pack_propagate(False)
    icon_wrap.pack(side="left", padx=(0, 12), pady=2)

    icon = tk.Label(icon_wrap, image=icon_img, bg=BG_CARD)
    icon.pack(expand=True)

    entry_col = tk.Frame(row, bg=BG_CARD)
    entry_col.pack(side="left", fill="x", expand=True)

    entry = tk.Entry(
        entry_col,
        bg=BG_CARD,
        fg=FG_TEXT,
        insertbackground=FG_TEXT,
        relief="flat",
        font=("Segoe UI", 11)
    )
    entry.pack(fill="x", pady=(0, 4))

    underline = tk.Frame(entry_col, bg=INPUT_LINE, height=1)
    underline.pack(fill="x")
    return entry


def load_icon(path, target_h=24):
    """Carga y redimensiona iconos."""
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


def splash_screen():
    """Pantalla de carga inicial."""
    splash = tk.Tk()
    splash.overrideredirect(True)
    centrar_ventana(splash, 350, 300)
    splash.configure(bg=BG_MAIN)

    tk.Label(
        splash,
        text="Cargando aplicación...",
        fg=FG_TEXT,
        bg=BG_MAIN,
        font=("Segoe UI", 14)
    ).pack(pady=30)

    canvas = tk.Canvas(splash, width=100, height=100, bg=BG_MAIN, highlightthickness=0)
    canvas.pack()

    arc = canvas.create_arc(
        10, 10, 90, 90,
        start=0,
        extent=120,
        outline=ACCENT,
        style="arc",
        width=4
    )

    percent_label = tk.Label(
        splash,
        text="0%",
        fg=FG_MUTED,
        bg=BG_MAIN,
        font=("Segoe UI", 12)
    )
    percent_label.pack(pady=10)

    progress = {"value": 0, "angle": 0}

    def animate():
        if progress["value"] >= 100:
            splash.destroy()
            login()
            return

        progress["value"] += 2
        progress["angle"] += 15

        canvas.itemconfig(arc, start=progress["angle"])
        percent_label.config(text=f'{progress["value"]}%')

        splash.after(35, animate)

    animate()
    splash.mainloop()


# ======================================================
# FINALIZAR LOGIN
# ======================================================
def finalizar_login(root, user):
    """Guarda sesión y abre el menú."""
    from Menu import crear_menu
    Sesion.usuario_actual = user
    try:
        if isinstance(user, dict):
            user.pop("password", None)
    except Exception:
        pass
    guardar_sesion(user)
    root.destroy()
    crear_menu()


# ======================================================
# LOGIN GOOGLE
# ======================================================
def login_google_proceso(root):
    """Proceso de login con Google (hilo)."""
    try:
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        CLIENT_SECRET_PATH = os.path.join(BASE_DIR, "client_secret.json")

        flow = InstalledAppFlow.from_client_secrets_file(
            CLIENT_SECRET_PATH,
            scopes=[
                "https://www.googleapis.com/auth/userinfo.email",
                "openid"
            ]
        )

        creds = flow.run_local_server(port=0)

        userinfo = requests.get(
            "https://www.googleapis.com/oauth2/v1/userinfo",
            params={"access_token": creds.token}
        ).json()

        email = userinfo["email"]
        google_id = userinfo["id"]

        cone = cconexion.cconexionBaseDeDatos()
        if cone is None:
            root.after(0, lambda: dialog_error(root, "Error", "No se pudo conectar a la base de datos."))
            return
        cursor = cone.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, email, es_admin, verificado
            FROM usuarios_login
            WHERE email = %s
        """, (email,))
        user = cursor.fetchone()

        if not user:
            cursor.execute("""
                INSERT INTO usuarios_login (email, google_id, verificado)
                VALUES (%s, %s, 1)
            """, (email, google_id))
            cone.commit()
            user = {
                "id": cursor.lastrowid,
                "email": email,
                "es_admin": 0,
                "verificado": 1
            }

        cone.close()
        root.after(0, lambda: finalizar_login(root, user))

    except Exception as e:
        log_error(f"Error login Google: {e}")
        root.after(0, lambda: dialog_error(root, "Error", "No se pudo iniciar sesión con Google."))
        


def login_google(root):
    """Lanza el login con Google en segundo plano."""
    threading.Thread(
        target=login_google_proceso,
        args=(root,),
        daemon=True
    ).start()


# ======================================================
# VERIFICACIÓN EMAIL (AISLADA Y SEGURA)
# ======================================================
def abrir_ventana_verificacion(root, email, password_hash, codigo):
    """Ventana para verificar el código de email."""
    codigo = str(codigo)
    from Dialogs import dialog_error, dialog_info
    win = tk.Toplevel(root)
    win.title("Verificación de cuenta")
    win.geometry("300x180")
    win.resizable(False, False)

    tk.Label(win, text="Ingresá el código enviado a tu email").pack(pady=10)

    entry = tk.Entry(win, justify="center", font=("Arial", 14))
    entry.pack(pady=10)

    def verificar():
        if entry.get().strip() != codigo:
            dialog_error(root, "Error", "Código incorrecto")
            return

        if Usuarios.existe_usuario(email):
            dialog_error(root, "Error", "La cuenta ya existe")
            win.destroy()
            return

        if not Usuarios.registrar_verificado(email, password_hash):
            dialog_error(root, "Error", "No se pudo crear la cuenta")
            
            return
        
        dialog_info(root, "Registro exitoso", "Cuenta creada correctamente")
        
        win.destroy()

    tk.Button(win, text="Verificar", command=verificar).pack(pady=10)


# ======================================================
# LOGIN UI
# ======================================================
def login():
    """Construye la UI de login."""

    root = tk.Tk()
    root.overrideredirect(True)
    centrar_ventana(root, 420, 550)
    root.resizable(False, False)
    root.configure(bg=BG_MAIN)

    gradient = tk.Canvas(root, highlightthickness=0, bd=0)
    gradient.place(x=0, y=0, relwidth=1, relheight=1)
    root.bind("<Configure>", lambda e: draw_gradient(gradient, BG_MAIN, BG_GRADIENT))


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
        text="✕",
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





    # =========================
    # CONTENT
    # =========================
    content = tk.Frame(root, bg=BG_MAIN)
    content.pack(fill="both", expand=True)

    card = tk.Frame(
        content,
        bg=BG_CARD,
        padx=30,
        pady=30,
        highlightbackground=BORDER,
        highlightthickness=1
    )
    card.place(relx=0.5, rely=0.5, anchor="center")

    # =========================
    # TEXT
    # =========================
    tk.Label(
        card,
        text="Bienvenido a StockARG",
        font=("Segoe UI", 20, "bold"),
        bg=BG_CARD,
        fg=FG_TEXT
    ).pack(pady=(0, 5))
    # =========================
    # ENTRIES
    # =========================
    base_dir = os.path.dirname(os.path.abspath(__file__))
    user_icon = load_icon(os.path.join(base_dir, "Assets", "usuario.png"))
    pass_icon = load_icon(os.path.join(base_dir, "Assets", "proteger.png"))
    root._login_icons = [user_icon, pass_icon]

    tk.Label(card, text="Email", fg=FG_MUTED, bg=BG_CARD).pack(anchor="w")
    email_entry = dark_entry_with_icon(card, user_icon)

    tk.Label(card, text="Contraseña", fg=FG_MUTED, bg=BG_CARD).pack(anchor="w", pady=(6, 0))
    password_entry = dark_entry_with_icon(card, pass_icon)
    password_entry.config(show="*")

    # =========================
    # ACTIONS
    # =========================
    def iniciar():
        if not email_entry.get().strip() or not password_entry.get().strip():
            dialog_error(root, "Error", "Por favor completar todos los campos")
            return
        user = Usuarios.login(email_entry.get(), password_entry.get())
        if user == "GOOGLE_SIN_PASSWORD":
            dialog_error(root, "Error", "La cuenta fue creada con Google. Usá \"Continuar con Google\".")
            return
        if not user:
            dialog_error(root, "Error", "Credenciales incorrectas")
            return
        finalizar_login(root, user)

    def registrar():
        email = email_entry.get()
        password = password_entry.get()
        if not email.strip() or not password.strip():
            dialog_error(root, "Error", "Por favor completar todos los campos")
            return

        if not email_valido(email):
            dialog_error(root, "Error", "Email inválido")
            return

        if not password_valida(password):
            dialog_error(root, "Error", "La contraseña debe tener al menos 8 caracteres\ny contener letras y números")
            return

        if Usuarios.existe_usuario(email):
            dialog_error(root, "Error", "El email ya está registrado")
            return

        codigo = generar_codigo()
        password_hash = hash_password(password)

        if not enviar_codigo(email, codigo):
            dialog_error(root, "Error", "No se pudo enviar el código")
            return

        abrir_ventana_verificacion(root,email, password_hash, codigo)

    dark_button(card, "Iniciar sesión", iniciar, primary=True)\
        .pack(fill="x", pady=(0, 10), ipady=10)

    dark_button(card, "Registrarse", registrar)\
        .pack(fill="x", pady=(0, 10), ipady=8)

    dark_button(card, "Continuar con Google", lambda: login_google(root))\
        .pack(fill="x", ipady=8)

    root.mainloop()

