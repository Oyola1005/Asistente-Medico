# screens/menu.py
from tkinter import messagebox
from tkinter import ttk

class PantallaMenu(ttk.Frame):
    def __init__(self, parent, abrir_app_callback):
        super().__init__(parent, padding=20)
        self._build_ui(abrir_app_callback)

    def _build_ui(self, abrir_app):
        titulo = ttk.Label(self, text="Menú principal", style="H2.TLabel")
        subtit = ttk.Label(self, text="Elige el tipo de consulta", style="Muted.TLabel")

        btns = ttk.Frame(self)
        btns.grid_columnconfigure(0, weight=1)
        btns.grid_columnconfigure(1, weight=1)

        # ---- Botones principales ----
        ttk.Button(
            btns, text="🧮 IMC (Asistente Nutricional)",
            style="Primary.TButton",
            command=lambda: abrir_app("IMC")
        ).grid(row=0, column=0, padx=8, pady=8, sticky="ew")

        ttk.Button(
            btns, text="🩺 Control Médico (Síntomas)",
            style="Primary.TButton",
            command=lambda: abrir_app("CONTROL")
        ).grid(row=0, column=1, padx=8, pady=8, sticky="ew")

        ttk.Button(
            btns, text="📋 Pacientes (Diabetes)",
            style="Primary.TButton",
            command=lambda: abrir_app("DIABETES")
        ).grid(row=1, column=0, padx=8, pady=8, sticky="ew")

        # ---- Botón URGENCIA (NUEVO, YA FUNCIONAL) ----
        ttk.Button(
            btns, text="🚑 Urgencia",
            style="Primary.TButton",
            command=lambda: abrir_app("URGENCIA")
        ).grid(row=1, column=1, padx=8, pady=8, sticky="ew")

        # ---- Otros módulos próximos ----
        ttk.Button(btns, text="🗓️ Consulta rutinaria", command=self._wip)\
            .grid(row=2, column=0, padx=8, pady=8, sticky="ew")

        ttk.Button(btns, text="🤰 Embarazo", command=self._wip)\
            .grid(row=2, column=1, padx=8, pady=8, sticky="ew")

        # ---- Layout ----
        titulo.pack(pady=(10, 2))
        subtit.pack(pady=(0, 16))
        btns.pack(fill="x")

    def _wip(self):
        messagebox.showinfo("En construcción", "Este módulo se habilitará más adelante.")
