# ui_theme.py
from tkinter import ttk

# Paleta (puedes cambiar colores cuando quieras)
PALETA = {
    "bg": "#ffffff",        # fondo general
    "bg_alt": "#f7fbff",    # fondo alterno suave (celeste)
    "primary": "#1f6f8b",   # azul salud
    "accent": "#2e8b57",    # verde salud
    "text": "#222222",
    "muted": "#6b7280",     # gris textos secundarios
    "border": "#e5e7eb"
}

FUENTES = {
    "h1": ("Segoe UI", 18, "bold"),
    "h2": ("Segoe UI", 16, "bold"),
    "h3": ("Segoe UI", 14, "bold"),
    "base": ("Segoe UI", 10),
    "mono": ("Consolas", 10),
}


def setup_theme(root):
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except:
        pass

    # -----------------------------
    # BASE
    # -----------------------------
    style.configure(".", background=PALETA["bg"], foreground=PALETA["text"])

    style.configure("TFrame", background=PALETA["bg"])
    style.configure("Card.TFrame", background=PALETA["bg"], padding=8)

    style.configure("TLabel", background=PALETA["bg"], foreground=PALETA["text"])
    style.configure("TEntry", padding=3)

    # -----------------------------
    # LABELFRAME (secciones)
    # -----------------------------
    style.configure(
        "TLabelframe",
        background=PALETA["bg"],
        bordercolor=PALETA["border"],
        relief="solid",
        borderwidth=1,
        padding=10
    )
    style.configure(
        "TLabelframe.Label",
        background=PALETA["bg"],
        foreground=PALETA["primary"],
        font=FUENTES["h3"]
    )

    # Secciones especiales mejoradas (para Control Médico)
    style.configure("Section.TLabelframe", padding=12, relief="solid", borderwidth=1, bordercolor=PALETA["border"])
    style.configure("Section.TLabelframe.Label", font=("Segoe UI", 10, "bold"), foreground=PALETA["primary"])

    # -----------------------------
    # BUTTONS
    # -----------------------------
    style.configure("TButton", padding=(10, 6))
    style.map("TButton",
              background=[("active", PALETA["bg_alt"])],
              foreground=[("disabled", PALETA["muted"])])

    # Botón Principal (CTA)
    style.configure(
        "Primary.TButton",
        background=PALETA["primary"],
        foreground="#ffffff",
        padding=(12, 8)
    )
    style.map("Primary.TButton",
              background=[("active", PALETA["accent"])])

    # -----------------------------
    # TOP LEVEL HEADERS
    # -----------------------------
    style.configure("H1.TLabel", font=FUENTES["h1"], foreground=PALETA["primary"])
    style.configure("H2.TLabel", font=FUENTES["h2"], foreground=PALETA["primary"])
    style.configure("Muted.TLabel", foreground=PALETA["muted"])

    # -----------------------------
    # KPI LABELS (Datos grandes)
    # -----------------------------
    style.configure(
        "KPI.TLabel",
        font=("Segoe UI", 14, "bold"),
        foreground=PALETA["accent"]
    )

    # -----------------------------
    # NOTEBOOK TABS
    # -----------------------------
    style.configure("TNotebook", background=PALETA["bg"])
    style.configure(
        "TNotebook.Tab",
        padding=(14, 7),
        foreground=PALETA["text"]
    )
    style.map(
        "TNotebook.Tab",
        background=[("selected", PALETA["bg_alt"])],
        foreground=[("selected", PALETA["primary"])]
    )
