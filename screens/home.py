# screens/home.py
from tkinter import ttk

class PantallaInicio(ttk.Frame):
    def __init__(self, parent, on_continue):
        super().__init__(parent, padding=20)
        self._build_ui(on_continue)

    def _build_ui(self, on_continue):
        titulo = ttk.Label(
            self,
            text="SISTEMA EXPERTO DE CONTROL MÉDICO",
            style="H1.TLabel"
        )
        subtit = ttk.Label(
            self,
            text="Asistente virtual para orientación de salud (uso educativo)",
            style="Muted.TLabel"
        )
        btn = ttk.Button(self, text="Click para continuar", style="Primary.TButton", command=on_continue)

        titulo.pack(pady=(40, 10))
        subtit.pack(pady=(0, 30))
        btn.pack(ipadx=10, ipady=6)
