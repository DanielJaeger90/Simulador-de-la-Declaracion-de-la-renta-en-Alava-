import tkinter as tk
from tkinter import messagebox
from calculos import calcular_renta
from pdf_generator import generar_pdf


def calcular():

    try:

        datos = {
            "rendimientos_trabajo": float(entry_rendimientos.get()),
            "seguridad_social": float(entry_seguridad.get()),
            "retencion_irpf": float(entry_retencion.get()),
            "bonificacion_trabajo": float(entry_bonificacion.get()),
            "pension_alimentos": float(entry_pension.get()),
            "alquiler_pagado": float(entry_alquiler.get()),
            "porcentaje_deduccion_alquiler": float(entry_porcentaje.get()) / 100,
            "limite_deduccion_alquiler": float(entry_limite.get())
        }

        resultado = calcular_renta(datos)

        generar_pdf(datos, resultado)

        resultado_final = resultado["resultado_renta"]

        if resultado_final > 0:
            label_resultado.config(
                text=f"Hacienda te devuelve: {resultado_final} €",
                fg="green"
            )

        elif resultado_final < 0:
            label_resultado.config(
                text=f"Tienes que pagar: {abs(resultado_final)} €",
                fg="red"
            )

        else:
            label_resultado.config(
                text="Resultado: 0 €",
                fg="black"
            )

    except:
        messagebox.showerror("Error", "Introduce valores válidos")


# ===== VENTANA =====

ventana = tk.Tk()
ventana.title("Calculadora Renta Álava")
ventana.geometry("420x520")


# ===== CAMPOS =====

tk.Label(ventana, text="Rendimientos trabajo").pack()
entry_rendimientos = tk.Entry(ventana)
entry_rendimientos.pack()

tk.Label(ventana, text="Seguridad Social").pack()
entry_seguridad = tk.Entry(ventana)
entry_seguridad.pack()

tk.Label(ventana, text="Retención IRPF").pack()
entry_retencion = tk.Entry(ventana)
entry_retencion.pack()

tk.Label(ventana, text="Bonificación trabajo").pack()
entry_bonificacion = tk.Entry(ventana)
entry_bonificacion.pack()

tk.Label(ventana, text="Pensión alimentos anual").pack()
entry_pension = tk.Entry(ventana)
entry_pension.pack()

tk.Label(ventana, text="Alquiler pagado").pack()
entry_alquiler = tk.Entry(ventana)
entry_alquiler.pack()

tk.Label(ventana, text="% deducción alquiler").pack()
entry_porcentaje = tk.Entry(ventana)
entry_porcentaje.pack()

tk.Label(ventana, text="Límite deducción alquiler").pack()
entry_limite = tk.Entry(ventana)
entry_limite.pack()


# ===== BOTÓN =====

tk.Button(
    ventana,
    text="Calcular renta",
    command=calcular
).pack(pady=20)


# ===== RESULTADO =====

label_resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 14, "bold")
)

label_resultado.pack(pady=10)


ventana.mainloop()