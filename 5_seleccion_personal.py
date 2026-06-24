import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# ---------------------------------------------------------
# 1. DEFINICIÓN DE VARIABLES Y RANGOS
# Usamos pasos de 0.01 en elegibilidad para mayor precisión
# ---------------------------------------------------------
edad = ctrl.Antecedent(np.arange(0, 61, 1), 'edad')
experiencia = ctrl.Antecedent(np.arange(0, 11, 1), 'experiencia')
elegibilidad = ctrl.Consequent(np.arange(0, 1.01, 0.01), 'elegibilidad')

# ---------------------------------------------------------
# 2. FUNCIONES DE PERTENENCIA (Los datos de tu guía)
# ---------------------------------------------------------
# EDAD
edad['muy_joven'] = fuzz.trimf(edad.universe, [0, 18, 25])
edad['madura'] = fuzz.trapmf(edad.universe, [18, 30, 35, 45])
edad['muy_madura'] = fuzz.trapmf(edad.universe, [35, 50, 60, 60])

# EXPERIENCIA
experiencia['baja'] = fuzz.trimf(experiencia.universe, [0, 0, 3])
experiencia['media'] = fuzz.trimf(experiencia.universe, [0, 3, 6])
experiencia['alta'] = fuzz.trapmf(experiencia.universe, [3, 8, 10, 10])

# ELEGIBILIDAD
elegibilidad['no_apto'] = fuzz.trimf(elegibilidad.universe, [0, 0, 0.4])
elegibilidad['medio_apto'] = fuzz.trimf(elegibilidad.universe, [0.1, 0.5, 0.9])
elegibilidad['apto'] = fuzz.trimf(elegibilidad.universe, [0.6, 1, 1])

# ---------------------------------------------------------
# 3. BASE DE REGLAS COMPLETA (Las 9 reglas)
# ---------------------------------------------------------
reglas = [
    ctrl.Rule(experiencia['baja'] & edad['muy_joven'], elegibilidad['no_apto']),
    ctrl.Rule(experiencia['media'] & edad['muy_joven'], elegibilidad['medio_apto']),
    ctrl.Rule(experiencia['alta'] & edad['muy_joven'], elegibilidad['medio_apto']),
    ctrl.Rule(experiencia['baja'] & edad['madura'], elegibilidad['no_apto']),
    ctrl.Rule(experiencia['media'] & edad['madura'], elegibilidad['medio_apto']),
    ctrl.Rule(experiencia['alta'] & edad['madura'], elegibilidad['apto']),
    ctrl.Rule(experiencia['baja'] & edad['muy_madura'], elegibilidad['no_apto']),
    ctrl.Rule(experiencia['media'] & edad['muy_madura'], elegibilidad['no_apto']),
    ctrl.Rule(experiencia['alta'] & edad['muy_madura'], elegibilidad['medio_apto'])
]

# ---------------------------------------------------------
# 4. CREACIÓN DEL SISTEMA
# ---------------------------------------------------------
sistema = ctrl.ControlSystem(reglas)
simulacion = ctrl.ControlSystemSimulation(sistema)

# ---------------------------------------------------------
# 5. EVALUACIÓN DE LOS CANDIDATOS
# ---------------------------------------------------------
candidatos = {
    "Maria": {"edad": 50, "experiencia": 3},
    "Eduardo": {"edad": 22, "experiencia": 3},
    "Carlos": {"edad": 37, "experiencia": 3.5},
    "Luis": {"edad": 38, "experiencia": 4.5}
}

print("="*50)
print("   RESULTADOS DE SELECCIÓN DE PERSONAL (INFERENCIA)")
print("="*50)

mejor_candidato = ""
puntaje_maximo = -1

for nombre, datos in candidatos.items():
    simulacion.input['edad'] = datos['edad']
    simulacion.input['experiencia'] = datos['experiencia']
    simulacion.compute()
    puntaje = simulacion.output['elegibilidad']
    
    print(f"Candidato: {nombre:<8} | Edad: {datos['edad']:<2} | Exp: {datos['experiencia']:<3} -> Elegibilidad: {puntaje:.4f}")
    
    if puntaje > puntaje_maximo:
        puntaje_maximo = puntaje
        mejor_candidato = nombre

print("-"*50)
print(f"=> CONCLUSIÓN FINAL: Se elegiría a {mejor_candidato.upper()} (Puntaje: {puntaje_maximo:.4f})")
print("="*50)