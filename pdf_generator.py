from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from datetime import datetime


def generar_pdf(datos, resultados):

    archivo = "simulacion_renta_alava.pdf"

    styles = getSampleStyleSheet()
    contenido = []

    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

    # ===== TITULO =====

    contenido.append(Paragraph("SIMULACIÓN DECLARACIÓN DE LA RENTA - ÁLAVA", styles['Title']))
    contenido.append(Spacer(1, 10))
    contenido.append(Paragraph(f"Fecha: {fecha}", styles['Normal']))
    contenido.append(Spacer(1, 25))

    # ===== CALCULO BASE =====

    contenido.append(Paragraph("CALCULO BASE", styles['Heading2']))
    tabla_base = Table([
        ["Rendimiento neto", resultados["rendimiento_neto"]],
        ["Rendimiento tras bonificación", resultados["rendimiento_bonificado"]],
        ["Base liquidable", resultados["base_liquidable"]]
    ])

    tabla_base.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.grey)
    ]))

    contenido.append(tabla_base)
    contenido.append(Spacer(1, 20))

    # ===== BASES SEPARADAS =====

    contenido.append(Paragraph("BASES SEPARADAS", styles['Heading2']))

    tabla_bases = Table([
        ["Base pensión", resultados["base_pension"]],
        ["Base restante", resultados["base_restante"]]
    ])

    tabla_bases.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.grey)
    ]))

    contenido.append(tabla_bases)
    contenido.append(Spacer(1, 20))

    # ===== CALCULO IRPF =====

    contenido.append(Paragraph("CALCULO IRPF", styles['Heading2']))

    tabla_irpf = Table([
        ["Cuota pensión", resultados["cuota_pension"]],
        ["Cuota resto", resultados["cuota_resto"]],
        ["Cuota íntegra", resultados["cuota_integra"]],
        ["Minoración cuota", 1783],
        ["Cuota tras minoración", resultados["cuota_tras_minoracion"]]
    ])

    tabla_irpf.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.grey)
    ]))

    contenido.append(tabla_irpf)
    contenido.append(Spacer(1, 20))

    # ===== DEDUCCIONES =====

    contenido.append(Paragraph("DEDUCCIONES", styles['Heading2']))

    tabla_deducciones = Table([
        ["Deducción alquiler", resultados["deduccion_alquiler"]]
    ])

    tabla_deducciones.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.grey)
    ]))

    contenido.append(tabla_deducciones)
    contenido.append(Spacer(1, 20))

    # ===== RESULTADO FINAL =====

    resultado = resultados["resultado_renta"]

    if resultado > 0:
        texto = f"HACIENDA TE DEVUELVE: {resultado} €"
        color = colors.green
    elif resultado < 0:
        texto = f"TIENES QUE PAGAR: {abs(resultado)} €"
        color = colors.red
    else:
        texto = "RESULTADO: 0 €"
        color = colors.black

    tabla_final = Table([[texto]])

    tabla_final.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.whitesmoke),
        ('TEXTCOLOR', (0,0), (-1,-1), color),
        ('FONTSIZE', (0,0), (-1,-1), 16),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('GRID', (0,0), (-1,-1), 1, colors.black)
    ]))

    contenido.append(tabla_final)
    contenido.append(Spacer(1, 20))

    contenido.append(
        Paragraph(
            "Documento generado por la calculadora de simulación de renta. "
            "Este cálculo es orientativo y no sustituye la declaración oficial.",
            styles['Italic']
        )
    )

    pdf = SimpleDocTemplate(archivo)
    pdf.build(contenido)

    print("PDF generado correctamente:", archivo)