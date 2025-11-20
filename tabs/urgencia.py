# tabs/urgencia.py

# --- bootstrap opcional para ejecutar este archivo solo ---
# (No es necesario si ejecutas desde app.py)
import os, sys
CURRENT_DIR = os.path.dirname(__file__)
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
# ----------------------------------------------------------

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from ui_theme import FUENTES

# Catálogo de situaciones frecuentes de urgencia con guía rápida
SITUACIONES = [
    ("hemorragia_abundante",  "Hemorragia abundante"),
    ("fractura_deformidad",   "Fractura / Deformidad evidente"),
    ("quemadura_grave",       "Quemadura grave o extensa"),
    ("trauma_craneo",         "Trauma de cráneo"),
    ("dificultad_respirar",   "Dificultad para respirar"),
    ("dolor_toracico",        "Dolor en el pecho"),
    ("convulsiones",          "Convulsiones"),
    ("herida_profunda",       "Corte/Herida profunda"),
    ("amputacion",            "Amputación parcial/total"),
    ("alergia_grave",         "Reacción alérgica grave"),
]

# Reglas simples de severidad (peso)
PESOS = {
    "hemorragia_abundante": 3.0,
    "fractura_deformidad":  2.5,
    "quemadura_grave":      2.5,
    "trauma_craneo":        3.0,
    "dificultad_respirar":  3.5,
    "dolor_toracico":       3.5,
    "convulsiones":         3.5,
    "herida_profunda":      2.0,
    "amputacion":           4.0,
    "alergia_grave":        4.0,
}

# Recomendaciones base (primeros auxilios orientativos)
RECOMENDACIONES = {
    "hemorragia_abundante": [
        "Presiona directamente con una gasa/paño limpio sobre la herida.",
        "Mantén la presión continua; no retires el paño si se humedece, añade otro encima.",
        "Eleva la zona afectada si es posible y no hay fractura sospechada."
    ],
    "fractura_deformidad": [
        "Inmoviliza la zona en la posición en la que se encuentre (no fuerces la alineación).",
        "Aplica compresas frías alrededor (no directamente sobre piel sin protección).",
        "Evita movimiento; traslada a un centro asistencial."
    ],
    "quemadura_grave": [
        "Enfría con agua a temperatura ambiente (10-20 min). No apliques hielo ni pomadas.",
        "Retira anillos/ropa ajustada si no está adherida a la piel.",
        "Cubre con paño limpio o gasa estéril."
    ],
    "trauma_craneo": [
        "Observa estado de conciencia; evita mover el cuello innecesariamente.",
        "Si hay vómitos, coloca de lado con cuidado de la columna.",
        "Vigila signos neurológicos y acude a emergencias."
    ],
    "dificultad_respirar": [
        "Afloja ropa ajustada y siéntalo ligeramente inclinado hacia adelante.",
        "Evita alimentos o líquidos.",
        "Busca atención de emergencia de inmediato."
    ],
    "dolor_toracico": [
        "Evita esfuerzos y mantén reposo; siéntate cómodo.",
        "Controla la respiración lentamente.",
        "Busca atención de emergencia de inmediato."
    ],
    "convulsiones": [
        "Protege la cabeza con algo blando; no introduzcas objetos en la boca.",
        "Retira objetos alrededor que puedan golpear.",
        "Tras el episodio, colócalo de lado y controla respiración."
    ],
    "herida_profunda": [
        "Limpia alrededor con agua si es posible; aplica presión directa.",
        "Cubre con gasa estéril y acude a evaluación médica.",
        "Si hay cuerpo extraño grande, no lo retires: inmoviliza alrededor."
    ],
    "amputacion": [
        "Controla la hemorragia con presión directa y elevación.",
        "Envuelve el segmento amputado en gasa limpia, colócalo en bolsa cerrada y esa bolsa en otra con hielo (no contacto directo).",
        "Traslada de inmediato a emergencias."
    ],
    "alergia_grave": [
        "Si la persona tiene autoinyector de adrenalina y sabe usarlo, úselo según indicación.",
        "Retira posible alérgeno y afloja ropa ajustada.",
        "Busca atención de emergencia de inmediato."
    ]
}

# Condiciones bandera roja (emergencia inmediata)
BANDERA_ROJA = {
    "hemorragia_abundante",
    "trauma_craneo",
    "dificultad_respirar",
    "dolor_toracico",
    "convulsiones",
    "amputacion",
    "alergia_grave"
}

def _calcular_severidad(seleccion: list[str], detalles: dict) -> tuple[str, float, bool]:
    score = sum(PESOS.get(s, 0) for s in seleccion)

    # Agravantes simples
    if detalles.get("perdida_conciencia"):
        score += 2.0
    if detalles.get("sangrado_continuo"):
        score += 1.5
    if detalles.get("minutos", 0) > 30:
        score += 0.5

    bandera = any(s in BANDERA_ROJA for s in seleccion)

    if score < 1.5:
        nivel = "MODERADO"
    elif score < 3.0:
        nivel = "ALTO"
    else:
        nivel = "CRÍTICO"
    return nivel, round(score, 2), bandera


def _generar_recs(seleccion: list[str], detalles: dict, nivel: str, bandera: bool) -> list[str]:
    recs = []
    for s in seleccion:
        recs += RECOMENDACIONES.get(s, [])

    # Recs generales según agravantes
    if detalles.get("sangrado_continuo"):
        recs.append("Mantén presión firme y continua. Si empapa, añade otra gasa encima sin retirar la anterior.")
    if detalles.get("perdida_conciencia"):
        recs.append("Controla respiración y pulso. Coloca de lado si respira y no hay lesión de columna evidente.")

    # Mensaje de urgencia
    if bandera or nivel == "CRÍTICO":
        recs.append("⚠ Prioriza llamar al número de emergencias de tu país y acudir a un centro asistencial de inmediato.")
    elif nivel == "ALTO":
        recs.append("⚠ Acude a un centro asistencial lo antes posible para evaluación.")
    else:
        recs.append("Observa evolución y busca evaluación si empeora o no mejora.")

    # Evitar medicación sin indicación
    recs.append("No administres medicamentos salvo indicación médica.")
    # Unificar sin duplicados
    final, visto = [], set()
    for r in recs:
        if r not in visto:
            final.append(r)
            visto.add(r)
    return final


def evaluar_urgencia(sit_vars, minutos_var, sangrado_var, conciencia_var, salida_box, kpi_sev_var, kpi_accion_var):
    seleccion = [key for (key, _), var in sit_vars if var.get() == 1]
    if not seleccion:
        messagebox.showwarning("Urgencia", "Selecciona al menos una situación.")
        return

    try:
        minutos = max(0, int(minutos_var.get() or "0"))
    except:
        messagebox.showerror("Urgencia", "Ingresa minutos válidos.")
        return

    detalles = {
        "minutos": minutos,
        "sangrado_continuo": bool(sangrado_var.get()),
        "perdida_conciencia": bool(conciencia_var.get()),
    }

    nivel, score, bandera = _calcular_severidad(seleccion, detalles)
    recs = _generar_recs(seleccion, detalles, nivel, bandera)

    # KPIs
    kpi_sev_var.set(f"{nivel} ({score:.2f})")
    kpi_accion_var.set("LLAMAR EMERGENCIAS" if (bandera or nivel == "CRÍTICO") else ("ACUDIR PRONTO" if nivel == "ALTO" else "VIGILAR"))

    # Salida
    salida_box.config(state="normal")
    salida_box.delete(1.0, "end")
    salida_box.insert("end", f"Situaciones: {', '.join(s for s in [etq for (k, etq) in SITUACIONES if k in seleccion])}\n")
    salida_box.insert("end", f"Tiempo de evolución: {minutos} min\n")
    salida_box.insert("end", f"Banderas: sangrado continuo={ 'sí' if detalles['sangrado_continuo'] else 'no' }, pérdida de conciencia={ 'sí' if detalles['perdida_conciencia'] else 'no' }\n")
    salida_box.insert("end", f"Severidad: {nivel}  |  Puntaje: {score:.2f}\n\n")
    salida_box.insert("end", "Recomendaciones:\n")
    for r in recs:
        salida_box.insert("end", f"• {r}\n")
    salida_box.insert("end", "\n*Guía orientativa de primeros auxilios. No reemplaza atención médica.*")
    salida_box.config(state="disabled")


def limpiar_form(sit_vars, minutos_var, sangrado_var, conciencia_var, salida_box, kpi_sev_var, kpi_accion_var):
    for _, v in sit_vars:
        v.set(0)
    minutos_var.set("")
    sangrado_var.set(0)
    conciencia_var.set(0)
    kpi_sev_var.set("—")
    kpi_accion_var.set("—")
    salida_box.config(state="normal")
    salida_box.delete(1.0, "end")
    salida_box.config(state="disabled")


def construir_tab_urgencia(notebook):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text="Urgencia")

    # Títulos
    ttk.Label(tab, text="Atención de Urgencias — Guía de Primeros Auxilios", style="H2.TLabel").pack(pady=(10, 2))
    ttk.Label(tab, text="Selecciona la situación y completa los detalles para obtener recomendaciones inmediatas.",
              style="Muted.TLabel").pack(pady=(0, 8))

    # KPIs
    kpi = ttk.Frame(tab)
    kpi.pack(fill="x", padx=10, pady=(0, 6))
    kpi.grid_columnconfigure(0, weight=1)
    kpi.grid_columnconfigure(1, weight=1)

    ttk.Label(kpi, text="Severidad", style="Muted.TLabel").grid(row=0, column=0, sticky="w")
    ttk.Label(kpi, text="Acción sugerida", style="Muted.TLabel").grid(row=0, column=1, sticky="w")

    kpi_sev_var = tk.StringVar(value="—")
    kpi_accion_var = tk.StringVar(value="—")

    ttk.Label(kpi, textvariable=kpi_sev_var, style="KPI.TLabel").grid(row=1, column=0, sticky="w", pady=(0, 6))
    ttk.Label(kpi, textvariable=kpi_accion_var, style="KPI.TLabel").grid(row=1, column=1, sticky="w", pady=(0, 6))

    # Cuerpo en dos columnas
    cols = ttk.Frame(tab)
    cols.pack(fill="x", padx=10, pady=4)
    cols.grid_columnconfigure(0, weight=1)
    cols.grid_columnconfigure(1, weight=2)

    # Selección de situaciones (2 columnas)
    box_sit = ttk.LabelFrame(cols, text="Selecciona situación", style="Section.TLabelframe")
    box_sit.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

    sit_vars = []
    for i, (key, etiqueta) in enumerate(SITUACIONES):
        var = tk.IntVar(value=0)
        ttk.Checkbutton(box_sit, text=etiqueta, variable=var)\
            .grid(row=i // 2, column=i % 2, sticky="w", padx=6, pady=4)
        sit_vars.append(((key, etiqueta), var))

    # Detalles
    box_dat = ttk.LabelFrame(cols, text="Detalles", style="Section.TLabelframe")
    box_dat.grid(row=0, column=1, sticky="nsew")

    def fila(lbl, r, c0=0, c1=1):
        ttk.Label(box_dat, text=lbl).grid(row=r, column=c0, sticky="e", padx=6, pady=6)
        holder = ttk.Frame(box_dat)
        holder.grid(row=r, column=c1, sticky="w", padx=6, pady=6)
        return holder

    minutos_var = tk.StringVar(value="")
    sangrado_var = tk.IntVar(value=0)
    conciencia_var = tk.IntVar(value=0)

    f1 = fila("Minutos desde el inicio:", 0)
    ttk.Entry(f1, textvariable=minutos_var, width=10).pack()

    ttk.Checkbutton(box_dat, text="Sangrado continuo que no cede con presión", variable=sangrado_var)\
        .grid(row=1, column=0, columnspan=2, sticky="w", padx=6, pady=6)
    ttk.Checkbutton(box_dat, text="Pérdida de conciencia / desmayo", variable=conciencia_var)\
        .grid(row=2, column=0, columnspan=2, sticky="w", padx=6, pady=6)

    # Resultado
    box_out = ttk.LabelFrame(tab, text="Recomendación inmediata", style="Section.TLabelframe")
    box_out.pack(padx=10, pady=8, fill="both", expand=True)

    salida_box = scrolledtext.ScrolledText(box_out, height=12, font=FUENTES["mono"])
    salida_box.pack(fill="both", expand=True, padx=6, pady=6)
    salida_box.config(state="disabled")

    # Botones
    btns = ttk.Frame(tab)
    btns.pack(pady=6)
    ttk.Button(
        btns, text="Evaluar", style="Primary.TButton",
        command=lambda: evaluar_urgencia(sit_vars, minutos_var, sangrado_var, conciencia_var,
                                         salida_box, kpi_sev_var, kpi_accion_var)
    ).pack(side="left", padx=6)
    ttk.Button(
        btns, text="Limpiar",
        command=lambda: limpiar_form(sit_vars, minutos_var, sangrado_var, conciencia_var,
                                     salida_box, kpi_sev_var, kpi_accion_var)
    ).pack(side="left", padx=6)

    return tab
