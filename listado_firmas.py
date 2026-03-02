from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

def generar_pdf_asistencia():
    # 1. Datos del CSV (Ya procesados y ordenados alfabéticamente)
    alumnos = [
        ("Aerodactyl", "Sicinius"), ("Articuno", "Verginius"), ("Bulbasaur", "Claudius"),
        ("Chansey", "Quinctius"), ("Charizard", "Julius"), ("Chikorita", "Geganius"),
        ("Cubone", "Aemilius"), ("Cyndaquil", "Hortensius"), ("Ditto", "Lartius"),
        ("Doduo", "Lucius"), ("Dratini", "Acilius"), ("Drowzee", "Appius"),
        ("Eevee", "Lucretius"), ("Electabuzz", "Pinarius"), ("Exeggcute", "Vibius"),
        ("Gastly", "Quintus"), ("Geodude", "Antonius"), ("Goldeen", "Caecilius"),
        ("Hitmonchan", "Livius"), ("Hitmonlee", "Furius"), ("Horsea", "Veturius"),
        ("Jigglypuff", "Valerius"), ("Jynx", "Minucius"), ("Kabuto", "Sergius"),
        ("Koffing", "Naevius"), ("Krabby", "Decimus"), ("Lapras", "Hostilius"),
        ("Machop", "Marcus"), ("Magikarp", "Foslius"), ("Magmar", "Pomponius"),
        ("Magnemite", "Gaius"), ("Manlius", "Scyther"), ("Meowth", "Cornelius"),
        ("Mew", "Fabricius"), ("Mewtwo", "Curtius"), ("Moltres", "Volumnius"),
        ("Mr. Mime", "Junius"), ("Omanyte", "Oppius"), ("Onix", "Sextus"),
        ("Pikachu", "Aurelius"), ("Pinsir", "Sulpicius"), ("Ponyta", "Octavius"),
        ("Porygon", "Menenius"), ("Psyduck", "Fabius"), ("Rhyhorn", "Papirius"),
        ("Seel", "Publius"), ("Slowpoke", "Tiberius"), ("Snorlax", "Tullius"),
        ("Squirtle", "Flavius"), ("Staryu", "Domitius"), ("Tangela", "Sempronius"),
        ("Tauros", "Aebutius"), ("Voltorb", "Numerius"), ("Zapdos", "Vitellius")
    ]

    # Ordenar por nombre (primer elemento de la tupla)
    alumnos.sort()

    # 2. Configuración del documento
    archivo_nombre = "Listado_Asistencia_Alumnos.pdf"
    doc = SimpleDocTemplate(archivo_nombre, pagesize=A4, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    elementos = []
    estilos = getSampleStyleSheet()

    # 3. Encabezado Único
    titulo = Paragraph("Listado Alumnos:", estilos['Title'])
    elementos.append(titulo)
    elementos.append(Spacer(1, 20))

    # 4. Crear tablas en grupos de 8
    for i in range(0, len(alumnos), 8):
        grupo = alumnos[i:i+8]
        
        # Cabecera de la tabla
        datos_tabla = [["Nombre y Apellidos", "Día 1 (Lunes)", "Día 2 (Jueves)"]]
        
        # Filas de alumnos
        for nombre, apellido in grupo:
            datos_tabla.append([f"{nombre} {apellido}", "________________", "________________"])

        # Estilo de la tabla
        t = Table(datos_tabla, colWidths=[200, 150, 150], rowHeights=25)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
        ]))
        
        elementos.append(t)
        elementos.append(Spacer(1, 25)) # Espacio entre bloques de 8

    # 5. Generar PDF
    doc.build(elementos)
    print(f"Archivo '{archivo_nombre}' generado con éxito.")

if __name__ == "__main__":
    generar_pdf_asistencia()