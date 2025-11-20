# data_pacientes.py
import json
import os
from datetime import datetime

RUTA_ARCHIVO = "pacientes_diabetes.json"


def _cargar_registros():
    """Devuelve la lista de pacientes guardados (o lista vacía si no existe el archivo)."""
    if not os.path.exists(RUTA_ARCHIVO):
        return []

    try:
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as f:
            datos = json.load(f)
            if isinstance(datos, list):
                return datos
            return []
    except Exception:
        # Si hay error de lectura/formato, devolvemos lista vacía
        return []


def guardar_paciente_diabetes(data: dict):
    """
    Agrega un paciente al archivo JSON.
    El diccionario 'data' viene del formulario (nombre, edad, sexo, etc.).
    """
    registros = _cargar_registros()

    # Añadimos fecha/hora de registro
    data_con_fecha = data.copy()
    data_con_fecha["fecha_registro"] = datetime.now().strftime("%Y-%m-%d %H:%M")

    registros.append(data_con_fecha)

    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(registros, f, ensure_ascii=False, indent=4)


def listar_pacientes_diabetes():
    """
    Retorna la lista de pacientes guardados.
    Cada elemento es un dict con los campos del formulario + 'fecha_registro'.
    """
    return _cargar_registros()
