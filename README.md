Calculadora de Renta – Álava (IRPF)

Aplicación en Python para simular el cálculo de la declaración de la renta en Álava, basada en una plantilla de cálculo que reproduce paso a paso el proceso de estimación del IRPF.

La herramienta permite introducir los datos del contribuyente, calcular el resultado de la declaración y generar un informe en PDF con todos los cálculos.

Características
Interfaz gráfica sencilla (Tkinter)
Cálculo paso a paso del IRPF
Separación de bases (pensión y resto)
Aplicación de minoración de cuota
Cálculo de deducción por alquiler
Resultado final claro (a pagar o a devolver)
Indicador visual:
🟢 Verde → Hacienda devuelve
🔴 Rojo → Hay que pagar
Generación automática de informe PDF
Posibilidad de compilar como ejecutable (.exe)
Datos que utiliza el cálculo

La simulación utiliza los siguientes datos de entrada:

Rendimientos del trabajo
Seguridad Social
Retención de IRPF
Bonificación por trabajo
Pensión de alimentos anual
Alquiler pagado
Porcentaje de deducción por alquiler
Límite de deducción por alquiler
Estructura del proyecto
calculadora-renta-alava

Tecnologías utilizadas
Python 3
Tkinter
ReportLab

Instalar dependencias:

pip install reportlab

Ejecutar la aplicación:

python interfaz.py
Aviso

Este programa es una herramienta de simulación orientativa y no sustituye la declaración oficial presentada ante la Hacienda Foral.
