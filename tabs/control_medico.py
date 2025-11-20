# tabs/control_medico.py
import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog
from tkinter import ttk

from sistema_experto_medico import SINTOMAS, evaluar_consulta
from ui_theme import FUENTES
from exporter_pdf import exportar_pdf  # 🆕 IMPORTACIÓN PARA PDF


# ---------------------------
#   Lógica de evaluación
# ---------------------------
def evaluar_gui(sint_vars, dias_var, temp_var, tos_tipo_var, disnea_var, salida_box,
                kpi_score_var=None, kpi_nivel_var=None):
    sintomas_seleccionados = [nombre for (nombre, _), var in sint_vars if var.get() == 1]
    if not sintomas_seleccionados:
        messagebox.showwarning("Control Médico", "Selecciona al menos un síntoma.")
        return

    try:
        dias = max(0, int(dias_var.get()))
    except:
        messagebox.showerror("Control Médico", "Ingresa un número válido en 'Días de evolución'.")
        return

    t_str = temp_var.get().strip()
    temp = None
    if t_str:
        try:
            temp = float(t_str.replace(",", "."))
        except:
            messagebox.showerror("Control Médico", "Temperatura inválida. Usa formato 37.5")
            return

    detalles = {
        "dias": dias,
        "temp": temp,
        "tos_tipo": tos_tipo_var.get() if tos_tipo_var.get() in ("seca", "flema") else None,
        "disnea": bool(disnea_var.get())
    }

    resultado = evaluar_consulta(sintomas_seleccionados, detalles)

    # KPI arriba: puntaje y nivel
    if kpi_score_var is not None:
        kpi_score_var.set(f"{resultado['score']:.2f}")
    if kpi_nivel_var is not None:
        kpi_nivel_var.set(resultado['nivel'].upper())

    # Salida detallada
    salida_box.config(state="normal")
    salida_box.delete(1.0, tk.END)
    salida_box.insert(tk.END, f"Fecha: {resultado['fecha']:%Y-%m-%d %H:%M}\n")
    salida_box.insert(tk.END, f"Síntomas: {', '.join(resultado['sintomas'])}\n")
    salida_box.insert(tk.END, f"Días de evolución: {resultado['detalles']['dias']}\n")
    if "fiebre" in sintomas_seleccionados:
        salida_box.insert(tk.END, f"Temperatura: {resultado['detalles']['temp'] if resultado['detalles']['temp'] is not None else 'no exacta'} °C\n")
    if "tos" in sintomas_seleccionados:
        salida_box.insert(tk.END, f"Tos: {resultado['detalles']['tos_tipo'] or 'no especificada'} | Disnea: {'sí' if resultado['detalles']['disnea'] else 'no'}\n")
    salida_box.insert(tk.END, f"Puntaje interno: {resultado['score']:.2f}  ->  Nivel: {resultado['nivel'].upper()}\n\n")
    salida_box.insert(tk.END, "Recomendaciones:\n")
    for r in resultado["recomendaciones"]:
        salida_box.insert(tk.END, f"{r}\n")
    salida_box.insert(tk.END, "\n*Este resultado es orientativo y no sustituye una evaluación médica.*")
    salida_box.config(state="disabled")


# ---------------------------
#   Construcción de la pestaña (UI)
# ---------------------------
def construir_tab_control_medico(notebook):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text="Control Médico")

    # Encabezado
    ttk.Label(tab, text="Sistema Experto para Control Médico", style="H2.TLabel").pack(pady=(10, 2))
    ttk.Label(
        tab,
        text="Selecciona síntomas, agrega detalles y obtén una orientación inmediata.",
        style="Muted.TLabel"
    ).pack(pady=(0, 8))

    # KPIs
    kpi_bar = ttk.Frame(tab)
    kpi_bar.pack(fill="x", padx=10, pady=(0, 6))
    kpi_bar.grid_columnconfigure(0, weight=1)
    kpi_bar.grid_columnconfigure(1, weight=1)

    ttk.Label(kpi_bar, text="Puntaje", style="Muted.TLabel").grid(row=0, column=0, sticky="w")
    ttk.Label(kpi_bar, text="Nivel", style="Muted.TLabel").grid(row=0, column=1, sticky="w")

    kpi_score_var = tk.StringVar(value="—")
    kpi_nivel_var = tk.StringVar(value="—")

    ttk.Label(kpi_bar, textvariable=kpi_score_var, style="KPI.TLabel").grid(row=1, column=0, sticky="w", pady=(0, 6))
    ttk.Label(kpi_bar, textvariable=kpi_nivel_var, style="KPI.TLabel").grid(row=1, column=1, sticky="w", pady=(0, 6))

    # Columnas
    cols = ttk.Frame(tab)
    cols.pack(fill="x", padx=10, pady=4)
    cols.grid_columnconfigure(0, weight=1)
    cols.grid_columnconfigure(1, weight=2)

    # Síntomas
    box_sint = ttk.LabelFrame(cols, text="Seleccione síntomas", style="Section.TLabelframe")
    box_sint.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

    sint_vars = []
    for i, (nombre, _) in enumerate(SINTOMAS):
        var = tk.IntVar(value=0)
        ttk.Checkbutton(box_sint, text=nombre, variable=var).grid(row=i // 2, column=i % 2, sticky="w", padx=6, pady=4)
        sint_vars.append(((nombre, _), var))

    # Detalles
    box_dat = ttk.LabelFrame(cols, text="Detalles", style="Section.TLabelframe")
    box_dat.grid(row=0, column=1, sticky="nsew")

    def fila(lbl, r):
        ttk.Label(box_dat, text=lbl).grid(row=r, column=0, sticky="e", padx=6, pady=6)
        frame = ttk.Frame(box_dat)
        frame.grid(row=r, column=1, sticky="w", padx=6, pady=6)
        return frame

    dias_var = tk.StringVar(value="0")
    temp_var = tk.StringVar(value="")
    tos_tipo_var = tk.StringVar(value="nn")
    disnea_var = tk.IntVar(value=0)

    ttk.Entry(fila("Días con los síntomas:", 0), textvariable=dias_var, width=10).pack()
    ttk.Entry(fila("Temperatura (°C):", 1), textvariable=temp_var, width=10).pack()
    ttk.Combobox(fila("Tipo de tos:", 2), textvariable=tos_tipo_var, values=["nn", "seca", "flema"], state="readonly", width=10).pack()
    ttk.Checkbutton(box_dat, text="Dificultad para respirar (disnea)", variable=disnea_var).grid(row=3, column=0, columnspan=2, sticky="w", padx=6, pady=6)

    # Resultado
    box_out = ttk.LabelFrame(tab, text="Resultado de la consulta", style="Section.TLabelframe")
    box_out.pack(padx=10, pady=8, fill="both", expand=True)

    salida_box = scrolledtext.ScrolledText(box_out, height=12, font=FUENTES["mono"])
    salida_box.pack(fill="both", expand=True, padx=6, pady=6)
    salida_box.config(state="disabled")

    # 🆕 Función para exportar PDF
    def guardar_reporte_pdf():
        contenido = salida_box.get("1.0", "end").strip()

        if not contenido:
            messagebox.showwarning("Guardar PDF", "No hay contenido para exportar.")
            return

        archivo = filedialog.asksaveasfilename(
            title="Guardar reporte como PDF",
            defaultextension=".pdf",
            filetypes=[("Archivo PDF", "*.pdf")]
        )
        if not archivo:
            return

        exportar_pdf(archivo, "Reporte de Control Médico", contenido)
        messagebox.showinfo("Guardado", f"El reporte se guardó en:\n{archivo}")

    # Botones
    btns = ttk.Frame(tab)
    btns.pack(pady=6)

    ttk.Button(
        btns, text="Evaluar", style="Primary.TButton",
        command=lambda: evaluar_gui(
            sint_vars, dias_var, temp_var, tos_tipo_var, disnea_var, salida_box,
            kpi_score_var, kpi_nivel_var
        )
    ).pack(side="left", padx=6)

    ttk.Button(
        btns, text="Limpiar",
        command=lambda: limpiar_form(sint_vars, dias_var, temp_var, tos_tipo_var, disnea_var, salida_box, kpi_score_var, kpi_nivel_var)
    ).pack(side="left", padx=6)

    # 🆕 BOTÓN PDF
    ttk.Button(
        btns, text="Guardar PDF 🧾", style="Primary.TButton",
        command=guardar_reporte_pdf
    ).pack(side="left", padx=6)

    return tab



def limpiar_form(sint_vars, dias_var, temp_var, tos_tipo_var, disnea_var, salida_box, kpi_score_var=None, kpi_nivel_var=None):
    for _, var in sint_vars:
        var.set(0)
    dias_var.set("0")
    temp_var.set("")
    tos_tipo_var.set("nn")
    disnea_var.set(0)
    salida_box.config(state="normal")
    salida_box.delete("1.0", "end")
    salida_box.config(state="disabled")
    if kpi_score_var is not None:
        kpi_score_var.set("—")
    if kpi_nivel_var is not None:
        kpi_nivel_var.set("—")
