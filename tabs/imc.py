# tabs/imc.py
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

def calcular_imc(entry_peso, entry_altura, entry_edad, nivel_actividad):
    try:
        peso = float(entry_peso.get())
        altura = float(entry_altura.get()) / 100.0  # cm -> m
        edad = int(entry_edad.get())
        actividad = nivel_actividad.get()

        if peso <= 0 or altura <= 0 or edad <= 0:
            raise ValueError

        imc = peso / (altura ** 2)

        if imc < 18.5:
            categoria = "Bajo peso"
            recomendacion = "Incluye más proteínas, carbohidratos complejos y grasas saludables en tu dieta."
        elif 18.5 <= imc < 25:
            categoria = "Peso normal"
            recomendacion = "Mantén una dieta equilibrada y continúa con actividad física regular."
        elif 25 <= imc < 30:
            categoria = "Sobrepeso"
            recomendacion = "Reduce azúcares y comidas procesadas. Aumenta tu actividad física."
        else:
            categoria = "Obesidad"
            recomendacion = "Consulta con un nutricionista para un plan personalizado y realiza ejercicio con frecuencia."

        if actividad == "Baja":
            recomendacion += " Intenta caminar al menos 30 minutos al día."
        elif actividad == "Moderada":
            recomendacion += " ¡Buen ritmo! Mantén tu constancia."
        elif actividad == "Alta":
            recomendacion += " Excelente nivel de actividad, recuerda mantener una buena hidratación."

        resultado_texto = (
            f"Tu IMC es: {imc:.2f}\n"
            f"Categoría: {categoria}\n\n"
            f"Recomendación:\n{recomendacion}"
        )
        messagebox.showinfo("Resultado Nutricional", resultado_texto)

    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa valores válidos en todos los campos.")

def construir_tab_imc(notebook):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text="Asistente Nutricional (IMC)")

    titulo = ttk.Label(tab, text="Asistente Virtual de Nutrición 🥗", style="H2.TLabel")
    titulo.pack(pady=10)

    frame = ttk.Frame(tab)
    frame.pack(pady=10)

    ttk.Label(frame, text="Edad (años):").grid(row=0, column=0, sticky="e", pady=5, padx=4)
    entry_edad = ttk.Entry(frame, width=10)
    entry_edad.grid(row=0, column=1, pady=5)

    ttk.Label(frame, text="Peso (kg):").grid(row=1, column=0, sticky="e", pady=5, padx=4)
    entry_peso = ttk.Entry(frame, width=10)
    entry_peso.grid(row=1, column=1, pady=5)

    ttk.Label(frame, text="Altura (cm):").grid(row=2, column=0, sticky="e", pady=5, padx=4)
    entry_altura = ttk.Entry(frame, width=10)
    entry_altura.grid(row=2, column=1, pady=5)

    ttk.Label(frame, text="Nivel de actividad:").grid(row=3, column=0, sticky="e", pady=5, padx=4)
    nivel_actividad = tk.StringVar(value="Moderada")
    ttk.Combobox(frame, textvariable=nivel_actividad, values=["Baja","Moderada","Alta"], state="readonly", width=12)\
        .grid(row=3, column=1, pady=5)

    ttk.Button(
        tab,
        text="Calcular IMC y Recomendación",
        style="Primary.TButton",
        command=lambda: calcular_imc(entry_peso, entry_altura, entry_edad, nivel_actividad)
    ).pack(pady=20)

    ttk.Label(tab, text="© 2025 Asistente Nutricional | Desarrollado por Ángel", style="Muted.TLabel")\
        .pack(side="bottom", pady=10)

    return tab
