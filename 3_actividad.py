import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# PASO 1: AGREGAR VARIABLES Y RANGOS (Menú 1 de tu guía)
# ---------------------------------------------------------
# Definimos el rango [0 1] que se ve en la captura de MATLAB
rango = np.arange(0, 1.1, 0.1)

# Agregamos las 2 entradas y 1 salida (Equivalente a Edit -> Add Variable)
input1 = ctrl.Antecedent(rango, 'input1')
input2 = ctrl.Antecedent(rango, 'input2')
output1 = ctrl.Consequent(rango, 'output1')

# ---------------------------------------------------------
# PASO 2: FUNCIONES DE PERTENENCIA (Menú 2 de tu guía)
# ---------------------------------------------------------
# Se definen los parámetros de forma triangular (trimf).
# El vector tiene 3 componentes: los 3 vértices del triángulo de menor a mayor.

# Configuramos la variable 'input1' con 3 funciones (mf1, mf2, mf3)
input1['mf1'] = fuzz.trimf(input1.universe, [0, 0, 0.5])
input1['mf2'] = fuzz.trimf(input1.universe, [0, 0.5, 1])
input1['mf3'] = fuzz.trimf(input1.universe, [0.5, 1, 1])

# Para input2 y output1, usamos una asignación automática para completar el sistema
input2.automf(3, names=['mf1', 'mf2', 'mf3'])
output1.automf(3, names=['mf1', 'mf2', 'mf3'])

# ---------------------------------------------------------
# PASO 3: VISUALIZACIÓN (Membership Function Editor)
# ---------------------------------------------------------
# Generamos la gráfica equivalente al editor visual
input1.view()

# Mostramos la ventana
plt.show()