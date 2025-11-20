from datetime import datetime

SINTOMAS = [
    ("dolor de cabeza", "Puede deberse a tensión o deshidratación. Descanse, tome agua y considere un analgésico suave si su médico lo permite."),
    ("fiebre", "Hidratación y reposo. Puede usar paracetamol en dosis segura si la fiebre es alta. Si supera 38.5°C por >48h, consulte."),
    ("tos", "Evite el frío y beba líquidos tibios. Si aparece dificultad para respirar o dolor de pecho, busque atención médica."),
    ("malestar de cuerpo", "Descanse, aliméntese de forma ligera e hidrate bien."),
    ("resfriado", "Higiene nasal, descanso e hidratación. Evite cambios bruscos de temperatura.")
]

BASE_PUNTAJE = {
    "dolor de cabeza": 0.8,
    "fiebre": 1.5,
    "tos": 1.0,
    "malestar de cuerpo": 0.6,
    "resfriado": 0.8
}

def calcular_nivel(sintomas: list[str], detalles: dict):
    score = sum(BASE_PUNTAJE.get(s, 0) for s in sintomas)
    score += min(detalles.get("dias", 0), 7) * 0.2  # hasta +1.4

    if "fiebre" in sintomas and detalles.get("temp") is not None:
        t = detalles["temp"]
        if t >= 38.0:
            score += 1.0
        if t >= 39.0:
            score += 0.5

    if "fiebre" in sintomas and "tos" in sintomas:
        score += 0.8
    if "resfriado" in sintomas and "malestar de cuerpo" in sintomas:
        score += 0.4

    bandera_roja = False
    if "tos" in sintomas and detalles.get("disnea"):
        score += 2.0
        bandera_roja = True

    if score < 1.0:
        nivel = "normal"
    elif score < 2.0:
        nivel = "suave"
    elif score < 3.5:
        nivel = "leve"
    else:
        nivel = "crítico"

    return nivel, score, bandera_roja

def generar_recomendaciones(sintomas: list[str], detalles: dict, nivel: str, bandera_roja: bool):
    recs = []
    mapa_recs = {nombre: rec for (nombre, rec) in SINTOMAS}
    for s in sintomas:
        recs.append(f"- {mapa_recs[s]}")

    if "fiebre" in sintomas:
        t = detalles.get("temp")
        if t is not None and t >= 38.5:
            recs.append("- Controle temperatura cada 6–8 h. Paracetamol en dosis segura si está indicado.")
        else:
            recs.append("- Si la fiebre aparece y desaparece, priorice hidratación y descanso.")

    if "tos" in sintomas:
        tos_tipo = detalles.get("tos_tipo")
        if tos_tipo == "seca":
            recs.append("- Vaporizaciones o duchas tibias pueden aliviar la tos seca.")
        elif tos_tipo == "flema":
            recs.append("- Mantenga buena hidratación para fluidificar secreciones.")
        if detalles.get("disnea"):
            recs.append("⚠ Dificultad para respirar: busque atención médica inmediata.")

    if detalles.get("dias", 0) >= 3 and nivel in ("leve", "crítico"):
        recs.append("- Dado el tiempo de evolución, considere evaluación médica si no mejora.")

    if nivel == "normal":
        recs.append("• Nivel: NORMAL. Mantenga hábitos saludables y observe evolución.")
    elif nivel == "suave":
        recs.append("• Nivel: SUAVE. Medidas domiciliarias y observación por 24–48 h.")
    elif nivel == "leve":
        recs.append("• Nivel: LEVE. Refuerce medidas y considere consulta si persiste.")
    else:
        recs.append("• Nivel: CRÍTICO. Priorice atención médica cuanto antes.")

    if bandera_roja and "⚠ Dificultad para respirar" not in " ".join(recs):
        recs.append("⚠ Signo de alarma detectado. Acuda a un centro de salud.")

    final, visto = [], set()
    for r in recs:
        if r not in visto:
            final.append(r)
            visto.add(r)
    return final

def evaluar_consulta(sintomas: list[str], detalles: dict):
    nivel, score, bandera = calcular_nivel(sintomas, detalles)
    recs = generar_recomendaciones(sintomas, detalles, nivel, bandera)
    return {
        "fecha": datetime.now(),
        "sintomas": sintomas,
        "detalles": detalles,
        "nivel": nivel,
        "score": round(score, 2),
        "recomendaciones": recs
    }
