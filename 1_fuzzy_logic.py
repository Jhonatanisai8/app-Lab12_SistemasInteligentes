import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. CREAR LAS VARIABLES (Equivalente al Menú 2)
# ---------------------------------------------------------
# Rango de 0 a 10. El último '1' es el salto de los valores.
fuerza = ctrl.Antecedent(np.arange(0, 11, 1), 'Fuerza')
# Supongamos que la salida es la "Aceleración" de 0 a 100
aceleracion = ctrl.Consequent(np.arange(0, 101, 1), 'Aceleracion')

# ---------------------------------------------------------
# 2. CREAR LAS FUNCIONES DE PERTENENCIA (Los triángulos)
# ---------------------------------------------------------
# .automf(3) crea automáticamente 3 categorías: poor, average, good 
# (puedes cambiarles el nombre después si quieres: baja, media, alta)
fuerza.automf(3)

# Para la salida, creamos los triángulos manualmente (inicio, pico, fin)
aceleracion['baja'] = fuzz.trimf(aceleracion.universe, [0, 0, 50])
aceleracion['media'] = fuzz.trimf(aceleracion.universe, [0, 50, 100])
aceleracion['alta'] = fuzz.trimf(aceleracion.universe, [50, 100, 100])

# ---------------------------------------------------------
# 3. VER LAS GRÁFICAS
# ---------------------------------------------------------
# Esto te abrirá una ventana con los triángulos, igual que MATLAB
fuerza.view()
aceleracion.view()
plt.show()