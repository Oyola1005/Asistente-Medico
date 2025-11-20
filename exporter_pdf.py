# exporter_pdf.py
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime


def exportar_pdf(nombre_archivo: str, titulo: str, contenido: str):
    """
    Genera un PDF simple con un título y un cuerpo de texto.
    - nombre_archivo: ruta completa del archivo .pdf a crear
    - titulo: título que irá en la parte superior
    - contenido: texto (con saltos de línea) que se mostrará en el cuerpo
    """
    c = canvas.Canvas(nombre_archivo, pagesize=letter)
    width, height = letter

    # Margenes
    margen_x = 50
    margen_superior = height - 60
    margen_inferior = 50

    # Título
    c.setFont("Helvetica-Bold", 16)
    c.drawString(margen_x, margen_superior, titulo)

    # Fecha actual bajo el título
    c.setFont("Helvetica", 9)
    fecha_str = datetime.now().strftime("%d/%m/%Y %H:%M")
    c.drawString(margen_x, margen_superior - 15, f"Generado el: {fecha_str}")

    # Cuerpo de texto
    c.setFont("Helvetica", 11)

    y = margen_superior - 40  # posición inicial
    line_height = 14

    for linea in contenido.splitlines():
        # Si no hay espacio, nueva página
        if y <= margen_inferior:
            c.showPage()
            c.setFont("Helvetica", 11)
            y = margen_superior

        # Dibujar línea
        c.drawString(margen_x, y, linea)
        y -= line_height

    c.save()
