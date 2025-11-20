import tkinter as tk
from tkinter import ttk, messagebox
import re

class DiabetesForm(ttk.Frame):
    def __init__(self, parent, on_save=None, show_exit_button=False):
        super().__init__(parent, padding=10)
        self.on_save = on_save
        self.configure(style="Card.TFrame")

        self.nombre_var = tk.StringVar()
        self.edad_var = tk.StringVar()
        self.sexo_var = tk.StringVar()
        self.correo_var = tk.StringVar()
        self.telefono_var = tk.StringVar()
        self.glucosa_var = tk.StringVar()

        titulo = ttk.Label(self, text="DATOS DEL PACIENTE", font=("Segoe UI", 14, "bold"))
        titulo.pack(pady=(0,10))

        cont = ttk.LabelFrame(self, text="Información Personal")
        cont.pack(fill="x", expand=True, padx=5, pady=5)

        ttk.Label(cont, text="Nombre:").grid(row=0, column=0, padx=6, pady=6, sticky="e")
        ttk.Entry(cont, textvariable=self.nombre_var, width=32).grid(row=0, column=1, padx=6, pady=6, sticky="w")

        ttk.Label(cont, text="Edad:").grid(row=1, column=0, padx=6, pady=6, sticky="e")
        ttk.Entry(cont, textvariable=self.edad_var, width=10).grid(row=1, column=1, padx=6, pady=6, sticky="w")

        ttk.Label(cont, text="Sexo:").grid(row=2, column=0, padx=6, pady=6, sticky="e")
        sexo_cb = ttk.Combobox(cont, textvariable=self.sexo_var, values=["Masculino", "Femenino", "Otro"], width=18, state="readonly")
        sexo_cb.grid(row=2, column=1, padx=6, pady=6, sticky="w")
        sexo_cb.set("Masculino")

        ttk.Label(cont, text="Correo:").grid(row=3, column=0, padx=6, pady=6, sticky="e")
        ttk.Entry(cont, textvariable=self.correo_var, width=32).grid(row=3, column=1, padx=6, pady=6, sticky="w")

        ttk.Label(cont, text="Teléfono:").grid(row=4, column=0, padx=6, pady=6, sticky="e")
        ttk.Entry(cont, textvariable=self.telefono_var, width=20).grid(row=4, column=1, padx=6, pady=6, sticky="w")

        ttk.Label(cont, text="Nivel de glucosa:").grid(row=5, column=0, padx=6, pady=6, sticky="e")
        gluc_cb = ttk.Combobox(cont, textvariable=self.glucosa_var, values=["Baja", "Normal", "Alta"], width=18, state="readonly")
        gluc_cb.grid(row=5, column=1, padx=6, pady=6, sticky="w")
        gluc_cb.set("Normal")

        btns = ttk.Frame(self)
        btns.pack(pady=10)

        ttk.Button(btns, text="Guardar", command=self._guardar).grid(row=0, column=0, padx=6)
        ttk.Button(btns, text="Limpiar", command=self.clear).grid(row=0, column=1, padx=6)

        if show_exit_button:
            ttk.Button(btns, text="Cerrar", command=self._cerrar_toplevel).grid(row=0, column=2, padx=6)

        style = ttk.Style(self)
        style.configure("Card.TFrame", background="#ffffff")
        style.configure("TLabelframe", background="#ffffff")
        style.configure("TLabelframe.Label", font=("Segoe UI", 10, "bold"))

    # API pública
    def get_data(self):
        data = {
            "nombre": self.nombre_var.get().strip(),
            "edad": self._parse_edad(self.edad_var.get()),
            "sexo": self.sexo_var.get(),
            "correo": self.correo_var.get().strip(),
            "telefono": self.telefono_var.get().strip(),
            "glucosa": self.glucosa_var.get(),
        }
        self._validar(data)
        return data

    def clear(self):
        self.nombre_var.set("")
        self.edad_var.set("")
        self.sexo_var.set("Masculino")
        self.correo_var.set("")
        self.telefono_var.set("")
        self.glucosa_var.set("Normal")

    # Internos
    def _guardar(self):
        try:
            data = self.get_data()
        except ValueError as e:
            messagebox.showerror("Validación", str(e), parent=self.winfo_toplevel())
            return

        if callable(self.on_save):
            try:
                self.on_save(data)
            except Exception as ex:
                messagebox.showerror("Error al guardar", f"Ocurrió un error:\n{ex}")
                return

        messagebox.showinfo("Éxito", "Datos del paciente guardados correctamente.")

    def _cerrar_toplevel(self):
        self.winfo_toplevel().destroy()

    def _parse_edad(self, s):
        s = s.strip()
        if not s.isdigit():
            raise ValueError("La edad debe ser un número.")
        edad = int(s)
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120.")
        return edad

    def _validar_correo(self, correo):
        patron = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        return re.match(patron, correo) is not None

    def _validar_telefono(self, tel):
        solo_dig = [c for c in tel if c.isdigit()]
        return len(solo_dig) >= 6

    def _validar(self, data):
        if not data["nombre"]:
            raise ValueError("Ingresa el nombre del paciente.")
        if not self._validar_correo(data["correo"]):
            raise ValueError("Correo inválido.")
        if not self._validar_telefono(data["telefono"]):
            raise ValueError("Teléfono inválido.")
        if data["glucosa"] not in ("Baja", "Normal", "Alta"):
            raise ValueError("Selecciona un nivel de glucosa válido.")
