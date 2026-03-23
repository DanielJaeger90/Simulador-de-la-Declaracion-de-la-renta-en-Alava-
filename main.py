from calculos import calcular_renta


print("\n===== CALCULADORA RENTA ÁLAVA =====\n")


# ===== INTRODUCCIÓN DE DATOS =====

rendimientos_trabajo = float(input("Introduce rendimientos del trabajo: "))
seguridad_social = float(input("Introduce seguridad social pagada: "))
retencion_irpf = float(input("Introduce retención IRPF: "))
bonificacion_trabajo = float(input("Introduce bonificación trabajo: "))
pension_alimentos = float(input("Introduce pensión alimentos anual: "))

alquiler_pagado = float(input("Introduce alquiler pagado: "))
porcentaje_deduccion_alquiler = float(input("Introduce % deducción alquiler (ej: 20): ")) / 100
limite_deduccion_alquiler = float(input("Introduce límite deducción alquiler: "))


# ===== CREAR DICCIONARIO DE DATOS =====

datos = {
    "rendimientos_trabajo": rendimientos_trabajo,
    "seguridad_social": seguridad_social,
    "retencion_irpf": retencion_irpf,
    "bonificacion_trabajo": bonificacion_trabajo,
    "pension_alimentos": pension_alimentos,
    "alquiler_pagado": alquiler_pagado,
    "porcentaje_deduccion_alquiler": porcentaje_deduccion_alquiler,
    "limite_deduccion_alquiler": limite_deduccion_alquiler
}


# ===== EJECUTAR CÁLCULO =====

resultado = calcular_renta(datos)


print("\n====== CALCULO BASE ======\n")

print("Rendimiento neto:", resultado["rendimiento_neto"])
print("Rendimiento tras bonificación:", resultado["rendimiento_bonificado"])
print("Base liquidable:", resultado["base_liquidable"])


print("\n====== BASES SEPARADAS ======\n")

print("Base pensión:", resultado["base_pension"])
print("Base restante:", resultado["base_restante"])


print("\n====== CALCULO IRPF ======\n")

print("Cuota pensión:", resultado["cuota_pension"])
print("Cuota resto:", resultado["cuota_resto"])
print("Cuota íntegra:", resultado["cuota_integra"])


print("\n====== AJUSTES ======\n")

print("Cuota tras minoración:", resultado["cuota_tras_minoracion"])


print("\n====== DEDUCCIONES ======\n")

print("Deducción alquiler:", resultado["deduccion_alquiler"])


print("\n====== RESULTADO FINAL ======\n")

print("Impuesto final:", resultado["impuesto_final"])
print("Retenciones:", datos["retencion_irpf"])


resultado_final = resultado["resultado_renta"]

print("\n------ RESULTADO RENTA ------\n")

if resultado_final > 0:
    print("Hacienda te devuelve:", resultado_final, "€")

elif resultado_final < 0:
    print("Tienes que pagar:", abs(resultado_final), "€")

else:
    print("Resultado: 0 €")