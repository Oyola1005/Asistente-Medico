# tabs/diabetes.py
from tkinter import ttk, messagebox, Toplevel
from mod_pacientes_diabetes import DiabetesForm
from data_pacientes import guardar_paciente_diabetes, listar_pacientes_diabetes


def construir_tab_diabetes(notebook):

    def on_save(data: dict):
        """
        Esta función se ejecuta cuando el usuario llena el formulario
        y hace clic en guardar.
        """
        try:
            guardar_paciente_diabetes(data)   # Guarda en JSON
            messagebox.showinfo(
                "Paciente guardado",
                "Los datos del paciente han sido registrados correctamente 🩺📁"
            )
        except Exception as e:
            messagebox.showerror(
                "Error al guardar",
                f"Ocurrió un error al guardar el registro:\n{e}"
            )

    def mostrar_historial():
        """
        Abre una ventana con el historial de pacientes registrados.
        """
        registros = listar_pacientes_diabetes()

        if not registros:
            messagebox.showinfo(
                "Historial vacío",
                "Aún no hay pacientes registrados en el historial."
            )
            return

        win = Toplevel()
        win.title("Historial de pacientes con diabetes")
        win.geometry("800x400")

        # Definimos las columnas
        columnas = ("nombre", "edad", "sexo", "correo", "telefono", "nivel_glucosa", "fecha_registro")
        encabezados = {
            "nombre": "Nombre",
            "edad": "Edad",
            "sexo": "Sexo",
            "correo": "Correo",
            "telefono": "Teléfono",
            "nivel_glucosa": "Glucosa (mg/dL)",
            "fecha_registro": "Fecha de registro",
        }

        frame_tabla = ttk.Frame(win)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        tree.pack(side="left", fill="both", expand=True)

        # Scrollbar vertical
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=tree.yview)
        scrollbar.pack(side="right", fill="y")
        tree.configure(yscrollcommand=scrollbar.set)

        # Configurar columnas y encabezados
        for col in columnas:
            tree.heading(col, text=encabezados[col])
            tree.column(col, width=110, anchor="w")

        # Insertar datos
        for paciente in registros:
            tree.insert(
                "",
                "end",
                values=(
                    paciente.get("nombre", ""),
                    paciente.get("edad", ""),
                    paciente.get("sexo", ""),
                    paciente.get("correo", ""),
                    paciente.get("telefono", ""),
                    paciente.get("nivel_glucosa", ""),
                    paciente.get("fecha_registro", ""),
                )
            )

    # Construcción visual de la pestaña
    frame = ttk.Frame(notebook)
    notebook.add(frame, text="Pacientes (Diabetes)")

    # Formulario de registro
    form = DiabetesForm(frame, on_save=on_save)
    form.pack(fill="both", expand=True, padx=10, pady=(10, 5))

    # Botón para ver historial
    btn_historial = ttk.Button(
        frame,
        text="Ver historial de pacientes",
        command=mostrar_historial
    )
    btn_historial.pack(pady=(0, 10))

    return frame
