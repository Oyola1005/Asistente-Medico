# tabs/diabetes.py
from tkinter import ttk
from mod_pacientes_diabetes import DiabetesForm

def construir_tab_diabetes(notebook):
    def on_save(data):
        print("Datos del paciente guardados:", data)

    frame = ttk.Frame(notebook)
    notebook.add(frame, text="Pacientes (Diabetes)")

    form = DiabetesForm(frame, on_save=on_save)
    form.pack(fill="both", expand=True)

    return frame
