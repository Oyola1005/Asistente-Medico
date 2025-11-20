# app.py
import tkinter as tk
from tkinter import ttk

from ui_theme import setup_theme
from screens.home import PantallaInicio
from screens.menu import PantallaMenu
from tabs.imc import construir_tab_imc
from tabs.control_medico import construir_tab_control_medico
from tabs.diabetes import construir_tab_diabetes
from tabs.urgencia import construir_tab_urgencia  # Tab Urgencia
from tabs.comidas_saludables import construir_tab_comidas_saludables  # 🆕 Tab Comidas saludables


def construir_app_principal(parent, on_back):
    """
    Crea el contenedor de la app con:
      - Barra superior con botón "Volver al menú"
      - Notebook con las pestañas:
          0: IMC
          1: Control Médico
          2: Pacientes (Diabetes)
          3: Urgencia
          4: Comidas saludables
    Devuelve (frame_app, notebook)
    """
    frame_app = ttk.Frame(parent)

    # --- Barra superior (toolbar) con botón de regreso ---
    toolbar = ttk.Frame(frame_app)
    toolbar.pack(fill="x")

    btn_back = ttk.Button(
        toolbar,
        text="⬅️ Volver al menú",
        style="Primary.TButton",
        command=on_back
    )
    btn_back.pack(side="left", padx=10, pady=8)

    titulo = ttk.Label(toolbar, text="Sistema Experto de Control Médico", style="H2.TLabel")
    titulo.pack(side="left", padx=8)

    # --- Notebook principal ---
    notebook = ttk.Notebook(frame_app)
    notebook.pack(fill="both", expand=True)

    construir_tab_imc(notebook)                    # índice 0
    construir_tab_control_medico(notebook)         # índice 1
    construir_tab_diabetes(notebook)               # índice 2
    construir_tab_urgencia(notebook)               # índice 3
    construir_tab_comidas_saludables(notebook)     # índice 4 🆕

    return frame_app, notebook


def main():
    root = tk.Tk()
    root.title("Sistema Experto de Control Médico")
    root.geometry("720x620")
    setup_theme(root)

    container = ttk.Frame(root)
    container.pack(fill="both", expand=True)

    estado = {"inicio": None, "menu": None, "app": None, "notebook": None}

    def mostrar(widget):
        for w in container.winfo_children():
            w.pack_forget()
        widget.pack(fill="both", expand=True)

    def ir_a_menu():
        if estado["menu"] is None:
            estado["menu"] = PantallaMenu(container, abrir_app_callback=abrir_app)
        mostrar(estado["menu"])

    def volver_menu():
        mostrar(estado["menu"])

    def abrir_app(tab_name: str):
        # Crea la app principal si no existe
        if estado["app"] is None or estado["notebook"] is None:
            app_frame, nb = construir_app_principal(container, on_back=volver_menu)
            estado["app"] = app_frame
            estado["notebook"] = nb

        # Router de pestañas
        idx = 0
        if tab_name == "IMC":
            idx = 0
        elif tab_name == "CONTROL":
            idx = 1
        elif tab_name == "DIABETES":
            idx = 2
        elif tab_name == "URGENCIA":
            idx = 3
        elif tab_name == "COMIDAS":      # 🆕 usarás este nombre desde el menú
            idx = 4

        mostrar(estado["app"])
        estado["notebook"].select(idx)

    # Pantalla de inicio
    estado["inicio"] = PantallaInicio(container, on_continue=ir_a_menu)
    mostrar(estado["inicio"])

    root.mainloop()


if __name__ == "__main__":
    main()
