# screens/tabs/comidas_saludables.py
import tkinter as tk
from tkinter import ttk

# Pequeña biblioteca de comidas saludables
RECETAS = [
    {
        "nombre": "Ensalada de quinoa con verduras",
        "tipo": "Almuerzo",
        "calorias": "≈ 380 kcal",
        "ingredientes": [
            "1/2 taza de quinoa cocida",
            "1/2 taza de pepino en cubos",
            "1/2 taza de tomate cherry en mitades",
            "1/4 taza de zanahoria rallada",
            "2 cdas de aceite de oliva",
            "Jugo de 1/2 limón",
            "Sal y pimienta al gusto"
        ],
        "preparacion": (
            "1. Cocina la quinoa y déjala enfriar.\n"
            "2. Mezcla las verduras en un bowl.\n"
            "3. Agrega la quinoa.\n"
            "4. Aliña con aceite de oliva, limón, sal y pimienta.\n"
            "5. Mezcla bien y sirve."
        )
    },
    {
        "nombre": "Avena con frutas y yogurt",
        "tipo": "Desayuno",
        "calorias": "≈ 320 kcal",
        "ingredientes": [
            "1/2 taza de avena",
            "1/2 taza de leche o bebida vegetal",
            "1/2 taza de yogurt natural",
            "1/2 plátano en rodajas",
            "Fresas o arándanos al gusto",
            "1 cdita de miel (opcional)",
            "1 cdita de semillas de chía o linaza"
        ],
        "preparacion": (
            "1. Cocina la avena con la leche hasta que espese.\n"
            "2. Sirve en un bowl y deja entibiar.\n"
            "3. Agrega el yogurt por encima.\n"
            "4. Añade las frutas picadas, las semillas y la miel.\n"
            "5. Disfruta como desayuno o merienda."
        )
    },
    {
        "nombre": "Wrap integral de pollo y verduras",
        "tipo": "Cena ligera",
        "calorias": "≈ 350 kcal",
        "ingredientes": [
            "1 tortilla integral grande",
            "80 g de pechuga de pollo a la plancha en tiras",
            "Hojas de lechuga",
            "Rodajas de tomate",
            "Tiras de zanahoria",
            "1 cda de yogurt natural o hummus",
            "Pizca de sal y pimienta"
        ],
        "preparacion": (
            "1. Unta el yogurt o hummus sobre la tortilla.\n"
            "2. Coloca las hojas de lechuga, tomate y zanahoria.\n"
            "3. Añade el pollo en tiras.\n"
            "4. Sazona ligeramente.\n"
            "5. Enrolla el wrap y córtalo por la mitad."
        )
    },
    {
        "nombre": "Snack de manzana con mantequilla de maní",
        "tipo": "Snack",
        "calorias": "≈ 180 kcal",
        "ingredientes": [
            "1 manzana en rodajas",
            "1–2 cdas de mantequilla de maní natural",
            "Canela en polvo (opcional)"
        ],
        "preparacion": (
            "1. Lava y corta la manzana en rodajas.\n"
            "2. Unta una capa fina de mantequilla de maní.\n"
            "3. Espolvorea canela si deseas.\n"
            "4. Ideal como snack de media mañana o tarde."
        )
    },
]


def construir_tab_comidas_saludables(notebook: ttk.Notebook):
    """Crea la pestaña de 'Comidas saludables' y la añade al Notebook."""

    tab = ttk.Frame(notebook)
    notebook.add(tab, text="Comidas saludables")

    # ── Layout principal ────────────────────────────────────────────────
    tab.columnconfigure(0, weight=1)
    tab.columnconfigure(1, weight=2)
    tab.rowconfigure(1, weight=1)

    # Título
    titulo = ttk.Label(
        tab,
        text="Librería de comidas saludables",
        style="H1.TLabel"  # si ya usas estilos en ui_theme, se verá bonito
    )
    titulo.grid(row=0, column=0, columnspan=2, sticky="w", padx=10, pady=(10, 0))

    subtitulo = ttk.Label(
        tab,
        text="Explora ideas de comidas con sus ingredientes y preparación.",
        style="Muted.TLabel"
    )
    subtitulo.grid(row=1, column=0, columnspan=2, sticky="w", padx=10, pady=(0, 10))

    # ── Panel izquierdo: lista + buscador ───────────────────────────────
    marco_izq = ttk.Labelframe(tab, text="Recetas disponibles")
    marco_izq.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)

    marco_izq.columnconfigure(0, weight=1)
    marco_izq.rowconfigure(1, weight=1)

    # Buscador
    search_var = tk.StringVar()

    ttk.Label(marco_izq, text="Buscar por nombre o tipo:").grid(
        row=0, column=0, sticky="w", padx=8, pady=(8, 2)
    )
    entry_buscar = ttk.Entry(marco_izq, textvariable=search_var)
    entry_buscar.grid(row=1, column=0, sticky="ew", padx=8)

    # Listbox de recetas
    recetas_var = tk.StringVar(value=[r["nombre"] for r in RECETAS])
    listbox = tk.Listbox(
        marco_izq,
        listvariable=recetas_var,
        height=10,
        activestyle="dotbox"
    )
    listbox.grid(row=2, column=0, sticky="nsew", padx=8, pady=8)

    # ── Panel derecho: detalle de la receta ─────────────────────────────
    marco_der = ttk.Labelframe(tab, text="Detalle de la receta")
    marco_der.grid(row=2, column=1, sticky="nsew", padx=10, pady=10)

    for i in range(2):
        marco_der.columnconfigure(i, weight=1)
    marco_der.rowconfigure(3, weight=1)

    nombre_var = tk.StringVar()
    tipo_var = tk.StringVar()
    calorias_var = tk.StringVar()

    ttk.Label(marco_der, text="Nombre:", style="H2.TLabel").grid(
        row=0, column=0, sticky="w", padx=8, pady=(8, 0)
    )
    ttk.Label(marco_der, textvariable=nombre_var).grid(
        row=0, column=1, sticky="w", padx=8, pady=(8, 0)
    )

    ttk.Label(marco_der, text="Tipo:", style="H2.TLabel").grid(
        row=1, column=0, sticky="w", padx=8
    )
    ttk.Label(marco_der, textvariable=tipo_var).grid(
        row=1, column=1, sticky="w", padx=8
    )

    ttk.Label(marco_der, text="Calorías aprox.:", style="H2.TLabel").grid(
        row=2, column=0, sticky="w", padx=8
    )
    ttk.Label(marco_der, textvariable=calorias_var).grid(
        row=2, column=1, sticky="w", padx=8
    )

    # Ingredientes
    ttk.Label(marco_der, text="Ingredientes:", style="H2.TLabel").grid(
        row=3, column=0, sticky="nw", padx=8, pady=(8, 0)
    )
    txt_ingredientes = tk.Text(
        marco_der,
        height=8,
        wrap="word",
        state="disabled"
    )
    txt_ingredientes.grid(row=3, column=1, sticky="nsew", padx=8, pady=(8, 0))

    # Preparación
    ttk.Label(marco_der, text="Preparación:", style="H2.TLabel").grid(
        row=4, column=0, sticky="nw", padx=8, pady=(8, 0)
    )
    txt_preparacion = tk.Text(
        marco_der,
        height=8,
        wrap="word",
        state="disabled"
    )
    txt_preparacion.grid(row=4, column=1, sticky="nsew", padx=8, pady=(8, 8))

    # ── Lógica interna: mostrar y filtrar ───────────────────────────────
    recetas_filtradas = list(RECETAS)  # copia para filtro

    def mostrar_receta(idx: int):
        if idx < 0 or idx >= len(recetas_filtradas):
            return
        receta = recetas_filtradas[idx]

        nombre_var.set(receta["nombre"])
        tipo_var.set(receta["tipo"])
        calorias_var.set(receta["calorias"])

        # Ingredientes
        txt_ingredientes.configure(state="normal")
        txt_ingredientes.delete("1.0", "end")
        for ing in receta["ingredientes"]:
            txt_ingredientes.insert("end", f"• {ing}\n")
        txt_ingredientes.configure(state="disabled")

        # Preparación
        txt_preparacion.configure(state="normal")
        txt_preparacion.delete("1.0", "end")
        txt_preparacion.insert("end", receta["preparacion"])
        txt_preparacion.configure(state="disabled")

    def on_listbox_select(event):
        seleccion = listbox.curselection()
        if not seleccion:
            return
        idx = seleccion[0]
        mostrar_receta(idx)

    listbox.bind("<<ListboxSelect>>", on_listbox_select)

    def filtrar(*_args):
        nonlocal recetas_filtradas
        texto = search_var.get().strip().lower()

        if not texto:
            recetas_filtradas = list(RECETAS)
        else:
            recetas_filtradas = [
                r for r in RECETAS
                if texto in r["nombre"].lower() or texto in r["tipo"].lower()
            ]

        # Actualizar listbox
        nombres = [r["nombre"] for r in recetas_filtradas]
        recetas_var.set(nombres)

        # Seleccionar la primera receta filtrada
        if nombres:
            listbox.selection_clear(0, "end")
            listbox.selection_set(0)
            listbox.event_generate("<<ListboxSelect>>")
        else:
            # Limpiar detalle
            nombre_var.set("")
            tipo_var.set("")
            calorias_var.set("")
            txt_ingredientes.configure(state="normal")
            txt_ingredientes.delete("1.0", "end")
            txt_ingredientes.configure(state="disabled")
            txt_preparacion.configure(state="normal")
            txt_preparacion.delete("1.0", "end")
            txt_preparacion.configure(state="disabled")

    # Filtrado cada vez que se escribe algo
    search_var.trace_add("write", filtrar)

    # Mostrar primera receta al iniciar
    if RECETAS:
        listbox.selection_set(0)
        mostrar_receta(0)
