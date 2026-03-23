def calcular_irpf(base):

    tipo_irpf = 0.23

    cuota = base * tipo_irpf

    return round(cuota, 2)


def calcular_renta(datos):

    resultados = {}

    # ===== CALCULO BASE =====

    resultados["rendimiento_neto"] = round(
        datos["rendimientos_trabajo"] - datos["seguridad_social"], 2
    )

    resultados["rendimiento_bonificado"] = round(
        resultados["rendimiento_neto"] - datos["bonificacion_trabajo"], 2
    )

    resultados["base_liquidable"] = round(
        resultados["rendimiento_bonificado"], 2
    )

    # ===== BASES SEPARADAS =====

    resultados["base_pension"] = round(datos["pension_alimentos"], 2)

    resultados["base_restante"] = round(
        resultados["base_liquidable"] - resultados["base_pension"], 2
    )

    # ===== CALCULO IRPF =====

    resultados["cuota_pension"] = calcular_irpf(resultados["base_pension"])

    resultados["cuota_resto"] = calcular_irpf(resultados["base_restante"])

    resultados["cuota_integra"] = round(
        resultados["cuota_pension"] + resultados["cuota_resto"], 2
    )

    # ===== MINORACION CUOTA =====

    minoracion = 1783

    resultados["cuota_tras_minoracion"] = round(
        resultados["cuota_integra"] - minoracion, 2
    )

    # ===== DEDUCCION ALQUILER =====

    deduccion_alquiler = (
        datos["alquiler_pagado"] *
        datos["porcentaje_deduccion_alquiler"]
    )

    resultados["deduccion_alquiler"] = round(
        min(deduccion_alquiler, datos["limite_deduccion_alquiler"]), 2
    )

    # ===== RESULTADO FINAL =====

    resultados["impuesto_final"] = round(
        resultados["cuota_tras_minoracion"] - resultados["deduccion_alquiler"], 2
    )

    resultados["resultado_renta"] = round(
        datos["retencion_irpf"] - resultados["impuesto_final"], 2
    )

    return resultados