from simpful import *

# Inicializamos el sistema difuso (Sugeno)
sistema_sugeno = FuzzySystem()

# Agregamos una salida constante típica de un modelo Sugeno
sistema_sugeno.set_crisp_output_value("baja", 25)

print("¡Modelo Sugeno inicializado correctamente en Python!")